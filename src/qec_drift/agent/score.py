"""Offline scoring of a frozen decoder package. No agent, provider or dataset access."""

from __future__ import annotations

import argparse
import json
import os
import stat
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from qec_drift.agent import causal, native


def snapshot(submission: Path) -> dict[str, bytes]:
    """Accept one decoder, one optional translation unit and optional calibration files."""
    files = {}
    total = 0
    for path in sorted(submission.iterdir()):
        if path.name not in {
            "decoder.py",
            "decoder.cpp",
            "nominal.stim",
            "train.npz",
            "val.npz",
            "deploy.npz",
        }:
            raise ValueError("Unexpected file in frozen submission")
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as f:
            info = os.fstat(f.fileno())
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
                raise ValueError("Expected a regular standalone file")
            limit = 1048576 if path.suffix in {".py", ".cpp"} else 500_000_000
            if not 0 < info.st_size <= limit or total + info.st_size > 750_000_000:
                raise ValueError("File size out of range")
            data = f.read(info.st_size + 1)
            if len(data) != info.st_size:
                raise ValueError("Submission changed while being read")
            files[path.name] = data
            total += len(data)
    if "decoder.py" not in files:
        raise ValueError("Missing decoder.py")
    return files


def score(submission, det, obs, ordinary, reference):
    """All comparisons are precomputed on the same ordered rows by the trusted host."""
    files = snapshot(submission)

    def one():
        with TemporaryDirectory(prefix="qab-replay-") as tmp:
            work = Path(tmp).resolve()
            for name, data in files.items():
                (work / name).write_bytes(data)
            native.build(work)
            return causal.stream(work, det, 300)

    predictions = causal.repeat(one(), one())
    result = causal.paired(
        predictions, obs, {"ordinary": ordinary, "reference": reference}, detections=det
    )
    result["error_rate"] = result["errors"] / result["shots"]
    return dict(protocol=causal.PROTOCOL, paired=result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("submission", type=Path)
    parser.add_argument("batch", type=Path)
    args = parser.parse_args()
    folder = args.submission.resolve(strict=True)
    if args.batch.resolve(strict=True).is_relative_to(folder):
        parser.error("The trusted batch must be outside the submission")
    with np.load(args.batch, allow_pickle=False) as f:
        if sorted(f.files) != ["det", "obs", "ordinary", "reference"]:
            parser.error("Expected det, obs, ordinary and reference")
        result = score(folder, f["det"], f["obs"], f["ordinary"], f["reference"])
    print(json.dumps(result, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
