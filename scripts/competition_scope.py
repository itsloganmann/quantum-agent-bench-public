"""Derive prospective roles from the immutable 52-version archive. Never dispatch."""

import csv
import hashlib
import io
import json
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

ARCHIVE = Path(__file__).resolve().parents[1] / "data/audits/codex-52-task-effort-scores.csv"
PIN = "92ff13a1ab0031beb472c9d17522b22802f93977f045cb595b70df101d7de161"
ROLES = {
    "pulse-budget-v4": "retired",
    "readout-window-v3": "retired",
    "pqc-migration-v5": "retired",
    "detector-transfer-v4": "retire_from_ranking",
    "pulse-retune-v4": "retire_from_ranking",
    "operating-windows-v2": "practice",
    "hardware-readout-weak-preparation-v3": "hardware_replay",
    "European call pricing v0": "encoding_check",
    "original three-environment evaluation": "review",
    "mixed-device-v3": "review",
}


def inventory(data=None):
    data = ARCHIVE.read_bytes() if data is None else data
    if hashlib.sha256(data).hexdigest() != PIN:
        raise ValueError("Review the new archive before changing its scope")
    grouped = defaultdict(list)
    for r in csv.DictReader(io.StringIO(data.decode())):
        grouped[r["environment"], r["task"], r["task_version"], r["prompt_revision"]].append(r)
    entries = []
    for (env, task, version, rev), rows in sorted(grouped.items()):
        if len(rows) != 52 or len({(r["model"], r["reasoning_effort"]) for r in rows}) != 52:
            raise ValueError("Incomplete or duplicate task")
        grades = [r for r in rows if r["state"] == "verified"]
        high = {
            r["model"]: f"{100 * Decimal(r['score_0_to_1']):.2f}"
            for r in grades
            if r["reasoning_effort"] == "high"
        }
        entries.append(
            dict(
                task=task,
                version=version,
                revision=rev,
                environment=env,
                role=ROLES[version],
                verified=len(grades),
                high_percent=high,
                tied_at_display_precision=len(high) > 1 and len(set(high.values())) == 1,
                ranked=False,
            )
        )
    return dict(archive=PIN, roles=dict(Counter(e["role"] for e in entries)), entries=entries)


def qualification_failure(scores, *, expected, labels=2):
    """One complete matched task or environment at the preselected settings."""
    if (
        not expected
        or set(scores) != set(expected)
        or len(scores) != len(expected)
        or len(scores) < 2
    ):
        return "missing matched settings"
    values = []
    for score in scores.values():
        if type(score) not in (int, float, Decimal):
            return "unscored"
        raw = Decimal(str(score)) * 100
        if not raw.is_finite() or not 0 < raw < 70:
            return "out of range"
        display = round(raw, labels)
        if not 0 < display < 70:
            return "rounded out of range"
        values.append(display)
    return "all tied" if len(set(values)) == 1 else None


if __name__ == "__main__":
    print(json.dumps(inventory(), indent=2, sort_keys=True))
