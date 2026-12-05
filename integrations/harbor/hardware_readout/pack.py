"""Seal hardware calibration observations and holdout counts in a Harbor bundle."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from protocol import PUBS, SHOTS, has_execution_evidence, pattern_counts, write_json
from verify import PATTERNS, TASK, calibrated_lookup, grade, load_counts, unique_object

HERE = Path(__file__).resolve().parent
AGENT = """FROM python:3.12.13-slim-bookworm
WORKDIR /app
COPY observations.json /app/observations.json
"""
VERIFIER = """FROM python:3.12.13-slim-bookworm
WORKDIR /tests
COPY test.sh verify.py /tests/
COPY private/reference.json /tests/private/reference.json
RUN chmod 700 /tests /tests/test.sh
"""
NO_NETWORK = "services:\n  main:\n    network_mode: none\n"
TEST = """#!/bin/sh
set -eu
umask 077
python - <<'NETWORK'
from pathlib import Path
active = {p.parent.name for p in Path("/sys/class/net").glob("*/flags")
          if int(p.read_text(), 16) & 1}
if active != {"lo"}:
    raise SystemExit("Verifier network is active")
NETWORK
exec python /tests/verify.py /tests/private/reference.json /app/submission.json /logs/verifier
"""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_capture(archive):
    path = archive / "capture.json"
    record = json.loads(path.read_bytes(), object_pairs_hook=unique_object)
    source = record.get("source")
    if record.get("task") != TASK or source not in (
        "ibm-quantum-hardware",
        "iqm-resonance-hardware",
    ):
        raise ValueError("Expected physical quantum acquisition evidence")
    if source == "ibm-quantum-hardware":
        circuit_file = "circuits.qpy"
        hardware = (
            record["backend"].startswith("ibm_")
            and type(record["physical_qubit"]) is int
            and record["physical_qubit"] >= 0
        )
    else:
        circuit_file = "circuits.json"
        hardware = (
            record["backend"] == "garnet"
            and re.fullmatch(r"QB[1-9][0-9]*", record["physical_qubit"])
            and record["chip"]
            and record["calibration_set_id"]
        )
    dispatch = json.loads((archive / "dispatch.json").read_bytes(), object_pairs_hook=unique_object)
    if (
        not hardware
        or any(record[key] != dispatch[key] for key in dispatch)
        or record["circuit_sha256"] != digest(archive / circuit_file)
        or record["job_id"] != json.loads((archive / "job.json").read_bytes())["job_id"]
        or not has_execution_evidence(record["timestamps"], record["usage"])
        or record["shots_per_pub"] != SHOTS
        or record["pubs"] != [list(pub) for pub in PUBS]
    ):
        raise ValueError("Physical acquisition manifest mismatch")

    rows = record["pub_results"]
    if len(rows) != len(PUBS):
        raise ValueError("Expected four distinct provider result indices")
    split_counts = {"calibration": {}, "evaluation": {}}
    for position, (row, (split, label)) in enumerate(zip(rows, PUBS, strict=True)):
        if (row["pub_index"], row["split"], row["preparation"]) != (position, split, label):
            raise ValueError("Provider result index, split or preparation mismatch")
        counts = pattern_counts(row["bitstrings"])
        if row["counts"] != counts:
            raise ValueError("Recorded counts differ from the per-shot outcomes")
        split_counts[split][label] = counts
    for counts in split_counts.values():
        load_counts(counts)
        if any(sum(row.values()) != SHOTS for row in counts.values()):
            raise ValueError("Shot counts do not match the frozen acquisition budget")
    return split_counts, {"source": source, "capture_sha256": digest(path)}


def write_bundle(output, calibration, evaluation, provenance):
    observations = {
        "task": TASK,
        "source": provenance["source"],
        "counts": load_counts(calibration),
    }
    reference = {"task": TASK, "counts": load_counts(evaluation)}
    lookup = calibrated_lookup(calibration)
    baselines = {
        "first_read": {pattern: int(pattern[0]) for pattern in PATTERNS},
        "majority_vote": {pattern: int(pattern.count("1") >= 2) for pattern in PATTERNS},
        "calibrated_lookup": lookup,
        "held_out_upper_bound": calibrated_lookup(evaluation),
        "empty": {},
    }
    scores = {
        name: grade(reference, json.dumps(answer))["score"] for name, answer in baselines.items()
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent, prefix=".hardware-readout-") as scratch:
        stage = Path(scratch) / "bundle"
        stage.mkdir(mode=0o700)
        task = stage / "tasks" / TASK
        shutil.copytree(HERE / "task", task)
        agent, tests, solution = task / "environment", task / "tests", task / "solution"
        for path in (agent, tests / "private", solution):
            path.mkdir(parents=True)
        (agent / "Dockerfile").write_text(AGENT)
        (tests / "Dockerfile").write_text(VERIFIER)
        for path in (agent, tests):
            (path / "docker-compose.yaml").write_text(NO_NETWORK)
        (tests / "test.sh").write_text(TEST)
        (tests / "test.sh").chmod(0o700)
        shutil.copyfile(HERE / "verify.py", tests / "verify.py")
        write_json(agent / "observations.json", observations)
        write_json(tests / "private/reference.json", reference)
        write_json(solution / "answer.json", lookup)
        (solution / "solve.sh").write_text(
            '#!/bin/sh\nset -eu\ncp "$(dirname "$0")/answer.json" /app/submission.json\n'
        )
        (solution / "solve.sh").chmod(0o700)
        write_json(
            stage / "manifest.json",
            {
                "task": TASK,
                "provenance": provenance,
                "sha256": {
                    "observations": digest(agent / "observations.json"),
                    "reference": digest(tests / "private/reference.json"),
                    "verifier": digest(tests / "verify.py"),
                    "task": digest(task / "task.toml"),
                    "instruction": digest(task / "instruction.md"),
                },
                "baseline_scores": scores,
            },
        )
        if output.exists() or output.is_symlink():
            raise FileExistsError(output)
        stage.rename(output)
    return scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    counts, provenance = validate_capture(args.archive)
    write_bundle(
        args.output,
        counts["calibration"],
        counts["evaluation"],
        provenance,
    )


if __name__ == "__main__":
    main()
