"""Verify deterministic grading on the eight already released readout fixtures."""

import json
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]


def check(dest):
    env = {k: v for k, v in os.environ.items() if not k.startswith("MISMATCH_")}
    result = subprocess.run(
        [
            sys.executable,
            "-Im",
            "qec_drift.readout_drift.evaluate",
            "--quick",
            "--tier",
            "hard",
            "--report",
            str(dest),
        ],
        check=True,
        capture_output=True,
        text=True,
        env=env,
        timeout=180,
    )
    report = json.loads(dest.read_text())
    rows = report["instances"]
    if (
        result.stdout.strip() != "0.5000"
        or report["summary"]["errors"] != 0
        or [r["seed"] for r in rows] != [4001, 4004, 4006, 4009, 4016, 4017, 4018, 4019]
        or [r["score"] for r in rows] != [0] * 4 + [1] * 4
    ):
        raise RuntimeError("Public reference replay differs from the published example")
    for row in rows:
        del row["runtime_s"]
    return report


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        first = check(Path(tmp) / "a.json")
        second = check(Path(tmp) / "b.json")
        if first != second:
            raise RuntimeError("Readout replay changed a non-timing field")
        print("Eight public cases graded identically twice. Score 0.5000, zero errors.")
