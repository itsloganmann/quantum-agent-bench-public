"""Versioned, one-shot-at-a-time decoding. The worker never receives future rows or labels."""

from __future__ import annotations

import hashlib
import os
import re
import selectors
import subprocess
import time
from pathlib import Path

import numpy as np

from qec_drift.agent import sandbox

PROTOCOL = "qec-causal-v1"
# stdout is a binary reply channel. User logging goes to the sink. Neither future
# events nor a file containing them exists in the child. Never unpickle its output.
WORKER = """
import os, sys, numpy as np
width = int(sys.argv[1])
reply = os.dup(1)
os.dup2(2, 1)
sys.path.insert(0, os.getcwd())
from decoder import decode
i = 0
while True:
    data = sys.stdin.buffer.read(width)
    if not data:
        break
    if len(data) != width:
        sys.exit(21)
    row = np.frombuffer(data, dtype=np.bool_).reshape(1, width).copy()
    answer = np.asarray(decode(row))
    if (answer.shape not in ((), (1,), (1,1)) or answer.dtype.kind not in 'biu'
            or answer.item() not in (0,1)):
        sys.exit(22)
    os.write(reply, i.to_bytes(8,"big") + bytes([int(answer.item())]))
    i += 1
"""


def stream(work: Path, detections: np.ndarray, timeout: float) -> np.ndarray:
    """Commit one bit before disclosing each next shot, with one deadline for the stream."""
    if (
        detections.ndim != 2
        or not all(detections.shape)
        or detections.dtype != np.bool_
        or not 0 < timeout < float("inf")
    ):
        raise ValueError("Expected a nonempty boolean detector matrix and finite time budget")
    end = time.monotonic() + timeout
    n, width = detections.shape

    def drive(proc):
        reader, writer = proc.stdout.fileno(), proc.stdin.fileno()
        os.set_blocking(reader, False)
        os.set_blocking(writer, False)
        out = bytearray(n)
        with selectors.DefaultSelector() as r, selectors.DefaultSelector() as w:
            r.register(reader, selectors.EVENT_READ)
            w.register(writer, selectors.EVENT_WRITE)

            def wait(sel):
                remaining = end - time.monotonic()
                if remaining <= 0 or not sel.select(remaining):
                    raise TimeoutError("causal decoder timed out")

            for i in range(n):
                pending = memoryview(detections[i].tobytes())
                while pending:
                    wait(w)
                    pending = pending[os.write(writer, pending) :]
                reply = bytearray()
                while len(reply) < 9:
                    wait(r)
                    part = os.read(reader, 10 - len(reply))
                    if not part:
                        raise ValueError("decoder stopped early or returned invalid shape or bit")
                    reply.extend(part)
                if len(reply) != 9 or int.from_bytes(reply[:8], "big") != i or reply[8] > 1:
                    raise ValueError("unexpected prediction frame")
                out[i] = reply[8]
            proc.stdin.close()
            wait(r)
            if os.read(reader, 1):
                raise ValueError("surplus prediction")
            if proc.wait(timeout=max(0.0, end - time.monotonic())):
                raise ValueError("decoder failed at shutdown")
        return np.frombuffer(bytes(out), np.bool_).reshape(-1, 1)

    try:
        return sandbox.isolated_stream(["-I", "-B", "-c", WORKER, str(width)], work, drive)
    except subprocess.TimeoutExpired as exc:
        raise TimeoutError("causal decoder timed out") from exc


def repeat(first, second):
    if first.shape != second.shape or not np.array_equal(first, second):
        raise ValueError("different predictions on isolated replay")
    return first


def _column(value):
    data = np.asarray(value)
    if (
        data.ndim not in (1, 2)
        or data.size != len(data)
        or not data.size
        or data.dtype.kind not in "biu"
        or not np.isin(data, [0, 1]).all()
    ):
        raise ValueError("expected one binary value per shot")
    return data.reshape(-1).astype(bool)


def paired(prediction, truth, references, *, detections=None):
    """Use the identical ordered shots for every comparator. Missing data cannot win."""
    p, y = _column(prediction), _column(truth)
    if p.size != y.size or not references:
        raise ValueError("unmatched comparison")
    identity = None
    if detections is not None:
        d = np.asarray(detections)
        if d.ndim != 2 or d.dtype != np.bool_ or len(d) != len(y) or not d.shape[1]:
            raise ValueError("unmatched detections")
        digest = hashlib.sha256(str(d.shape).encode())
        digest.update(d.tobytes())
        digest.update(y.tobytes())
        identity = digest.hexdigest()
    bad = p != y
    comparisons = {}
    for name, ref in references.items():
        other = _column(ref)
        if other.size != y.size:
            raise ValueError("unmatched comparison")
        was_bad = other != y
        fixed = int(np.count_nonzero(was_bad & ~bad))
        added = int(np.count_nonzero(~was_bad & bad))
        comparisons[name] = dict(
            errors=int(was_bad.sum()),
            fixed=fixed,
            introduced=added,
            net_saved=fixed - added,
            disagreements=fixed + added,
            identical_predictions=not bool(fixed + added),
        )
    return dict(
        shots=int(p.size),
        batch_sha256=identity,
        errors=int(bad.sum()),
        comparisons=comparisons,
        prediction_sha256=hashlib.sha256(p.tobytes()).hexdigest(),
    )


def _check_breakdown(item):
    """Every reference must describe a possible pairing with the reported errors."""
    shots, errors = item["shots"], item["errors"]
    if "error_rate" in item:
        rate = item["error_rate"]
        if type(rate) not in (float, int) or rate != errors / shots:
            raise ValueError("Inconsistent counts and error rate")

    comparisons = item.get("comparisons")
    if not isinstance(comparisons, dict) or not comparisons:
        raise ValueError("Missing paired comparisons")
    fields = ("errors", "fixed", "introduced", "net_saved", "disagreements")
    for row in comparisons.values():
        if not isinstance(row, dict) or any(type(row.get(k)) is not int for k in fields):
            raise ValueError("Missing paired counts")
        other, fixed, added = row["errors"], row["fixed"], row["introduced"]
        # A fix consumes a reference error. A new error consumes a reference success.
        if (
            not 0 <= fixed <= other <= shots
            or not 0 <= added <= shots - other
            or errors != other - fixed + added
            or row["net_saved"] != fixed - added
            or row["disagreements"] != fixed + added
            or row.get("identical_predictions") is not (fixed + added == 0)
        ):
            raise ValueError("Inconsistent counts in paired comparison")


def compare_runs(candidate, reference):
    """Positive savings mean fewer candidate errors than reference errors."""
    for record in (candidate, reference):
        if (
            not isinstance(record, dict)
            or record.get("protocol") != PROTOCOL
            or not isinstance(record.get("paired"), dict)
        ):
            raise ValueError("Missing causal evidence")
        item = record["paired"]
        if (
            any(
                not isinstance(item.get(key), str)
                or not re.fullmatch("[0-9a-f]{64}", item[key])
                for key in ("batch_sha256", "prediction_sha256")
            )
            or type(item.get("shots")) is not int
            or item["shots"] <= 0
            or type(item.get("errors")) is not int
            or not 0 <= item["errors"] <= item["shots"]
        ):
            raise ValueError("Missing causal evidence")
        _check_breakdown(item)
    a, b = candidate["paired"], reference["paired"]
    if a["batch_sha256"] != b["batch_sha256"] or a["shots"] != b["shots"]:
        raise ValueError("Different ordered shots")
    same = a["prediction_sha256"] == b["prediction_sha256"]
    if same and a["errors"] != b["errors"]:
        raise ValueError("Inconsistent counts for identical predictions")
    if not same and a["errors"] == b["errors"] and a["errors"] in (0, a["shots"]):
        raise ValueError("Binary predictions must agree at zero or full error")
    return {
        "shots": a["shots"],
        "net_saved": b["errors"] - a["errors"],
        "same_predictions": same,
    }
