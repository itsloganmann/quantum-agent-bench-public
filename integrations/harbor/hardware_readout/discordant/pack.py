"""Export discordant-readout counts to separate Harbor agent and verifier images."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from verify import calibrated_lookup, class_counts, grade

HERE = Path(__file__).resolve().parent
TASK = "hardware-readout-discordant-v2"
AGENT = """FROM python:3.12.13-slim-bookworm
WORKDIR /app
COPY observations.json /app/observations.json
"""
VERIFIER = """FROM python:3.12.13-slim-bookworm
COPY test.sh verify.py /tests/
COPY private/reference.json /tests/private/reference.json
RUN chmod 700 /tests /tests/test.sh
WORKDIR /tests
"""
OFFLINE = "services:\n  main:\n    network_mode: none\n"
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


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")


def export(splits, destination):
    manifest = json.loads((splits / "manifest.json").read_bytes())
    calibration_file = splits / "calibration.json"
    reference_file = splits / "evaluation.json"
    instruction = HERE / "task/instruction.md"
    if (
        manifest["task"] != TASK
        or manifest["calibration_sha256"] != digest(calibration_file)
        or manifest["evaluation_sha256"] != digest(reference_file)
    ):
        raise ValueError("Sealed calibration and evaluation hashes must match the manifest")
    calibration = json.loads(calibration_file.read_bytes())
    evaluation = json.loads(reference_file.read_bytes())
    if any(
        count < 20
        for split in (calibration, evaluation)
        for count in class_counts(split["counts"]).values()
    ):
        raise ValueError("Expected 20 or more discordant shots per preparation per split")
    answer = calibrated_lookup(calibration["counts"])
    expected_reward = grade(evaluation, json.dumps(answer))["score"]
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    with TemporaryDirectory(dir=destination.parent, prefix=".discordant-harbor-") as scratch:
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
            (path / "docker-compose.yaml").write_text(OFFLINE)
        (tests / "test.sh").write_text(TEST)
        (tests / "test.sh").chmod(0o700)
        shutil.copyfile(HERE / "verify.py", tests / "verify.py")
        shutil.copyfile(calibration_file, agent / "observations.json")
        shutil.copyfile(reference_file, tests / "private/reference.json")
        write_json(solution / "answer.json", answer)
        (solution / "solve.sh").write_text(
            '#!/bin/sh\nset -eu\ncp "$(dirname "$0")/answer.json" /app/submission.json\n'
        )
        (solution / "solve.sh").chmod(0o700)
        write_json(
            stage / "manifest.json",
            {
                "task": TASK,
                "observations_sha256": manifest["calibration_sha256"],
                "reference_sha256": manifest["evaluation_sha256"],
                "instruction_sha256": digest(instruction),
                "verifier_sha256": digest(HERE / "verify.py"),
                "calibrated_lookup_score": expected_reward,
            },
        )
        stage.rename(destination)
    return expected_reward


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sealed_splits", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    print(json.dumps({"calibrated_lookup_score": export(args.sealed_splits, args.output)}))


if __name__ == "__main__":
    main()
