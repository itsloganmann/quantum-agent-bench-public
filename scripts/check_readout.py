"""Verify deterministic grading on the eight already released readout fixtures."""

import json
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

RULES = ["fix", "fix", "diagnosis_only", "fix"] + ["control"] * 4
EXPECTED_SUMMARY = {
    "score": 0.5,
    "false_alarm_rate": 0.0,
    "miss_rate": 1.0,
    "n_fix": RULES.count("fix"),
    "n_diagnosis_only": RULES.count("diagnosis_only"),
    "n_control": RULES.count("control"),
    "errors": 0,
    "tier": "hard",
    "rubric": "readout_drift/rubric-v1",
}


def expected_rubric(rule):
    unchanged = int(rule == "control")
    correction = "fix_gap" if rule == "fix" else "no_harm"
    return {
        "valid_answer": {"v": 1, "w": 0, "gate": True},
        "change_call": {"v": unchanged, "w": 0.15, "gate": True},
        correction: {"v": int(rule != "fix"), "w": 0.6},
        "kinds": {"v": unchanged, "w": 0.15},
        "magnitudes": {"v": unchanged, "w": 0.1},
    }


def matches_reference(actual, expected):
    """Compare numeric values without treating JSON flags as 0 or 1."""
    if isinstance(expected, dict):
        return (
            isinstance(actual, dict)
            and actual.keys() == expected.keys()
            and all(matches_reference(actual[k], v) for k, v in expected.items())
        )
    if isinstance(actual, bool) or isinstance(expected, bool):
        return actual is expected
    return actual == expected


def unique_fields(pairs):
    record = dict(pairs)
    if len(record) != len(pairs):
        raise RuntimeError("Duplicate field in public readout report")
    return record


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
        stdout=subprocess.PIPE,
        text=True,
        env=env,
        timeout=180,
    )
    report = json.loads(dest.read_text(), object_pairs_hook=unique_fields)
    rows = report["instances"]
    summary = report.get("summary")
    if (
        result.stdout.strip() != "0.5000"
        or report.get("score") != EXPECTED_SUMMARY["score"]
        or not isinstance(summary, dict)
        or any(
            not matches_reference(summary.get(key), expected)
            for key, expected in EXPECTED_SUMMARY.items()
        )
        or [r["seed"] for r in rows] != [4001, 4004, 4006, 4009, 4016, 4017, 4018, 4019]
        or [r["rule"] for r in rows] != RULES
        or any("error" in r or r["changed"] is not False or r["reported"] != {} for r in rows)
        or any(
            not matches_reference(row.get("score"), int(rule == "control"))
            or not matches_reference(row.get("rubric"), expected_rubric(rule))
            for row, rule in zip(rows, RULES, strict=True)
        )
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
