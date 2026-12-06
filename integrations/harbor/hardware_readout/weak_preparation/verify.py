"""Balanced assignment accuracy for two physical pulse settings."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from statistics import fmean

TASK = "hardware-readout-weak-preparation-v3"
SETTINGS = ("a", "b")
LABELS = ("0", "1")
PATTERNS = tuple("".join(bits) for bits in itertools.product("01", repeat=3))
KEYS = tuple(setting + pattern for setting in SETTINGS for pattern in PATTERNS)


def unique_json(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def validate_counts(counts):
    if not isinstance(counts, dict) or counts.keys() != set(SETTINGS):
        raise ValueError("Expected calibration settings a and b")
    for group in counts.values():
        if not isinstance(group, dict) or group.keys() != set(LABELS):
            raise ValueError("Expected both preparation labels for every setting")
        for row in group.values():
            if (
                not isinstance(row, dict)
                or row.keys() != set(PATTERNS)
                or any(type(n) is not int or n < 0 for n in row.values())
                or not sum(row.values())
            ):
                raise ValueError("Expected nonempty counts for the eight read patterns")
    return counts


def fit(counts):
    """Choose the more likely preparation for each pattern under equal priors."""
    validate_counts(counts)
    answer = {}
    for setting, group in counts.items():
        n0, n1 = (sum(group[label].values()) for label in LABELS)
        for pattern in PATTERNS:
            answer[setting + pattern] = int(group["1"][pattern] * n0 > group["0"][pattern] * n1)
    return answer


def grade(reference, raw):
    counts = validate_counts(reference["counts"])
    try:
        answer = json.loads(raw, object_pairs_hook=unique_json)
    except (ValueError, RecursionError):
        answer = None
    if (
        not isinstance(answer, dict)
        or answer.keys() != set(KEYS)
        or any(type(value) is not int or value not in (0, 1) for value in answer.values())
    ):
        return {
            "score": 0.0,
            "valid_submission": False,
            "cases": [
                {
                    "case": "submission",
                    "score": 0.0,
                    "rubric": {"schema": {"v": 0.0, "w": 1.0, "field": ""}},
                }
            ],
        }
    rows = []
    accuracy = []
    for setting, group in counts.items():
        n0, n1 = (sum(group[label].values()) for label in LABELS)
        for label, n in zip(LABELS, (n0, n1), strict=True):
            accuracy.append(
                sum(
                    group[label][pattern]
                    for pattern in PATTERNS
                    if answer[setting + pattern] == int(label)
                )
                / n
            )
        for pattern in PATTERNS:
            masses = (group["0"][pattern] / n0 / 4, group["1"][pattern] / n1 / 4)
            total = sum(masses)
            if not total:
                continue
            key = setting + pattern
            chosen = answer[key]
            score = masses[chosen] / total
            rows.append(
                {
                    "case": key,
                    "score": score,
                    "rubric": {"assignment": {"v": score, "w": 1.0, "field": "/" + key}},
                    "weight_in_task": total,
                    "overlap_loss": min(masses),
                    "above_empirical_minimum_loss": max(masses) - masses[chosen],
                }
            )
    return {"score": fmean(accuracy), "valid_submission": True, "cases": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("submission", type=Path)
    parser.add_argument("logs", type=Path)
    args = parser.parse_args()
    path = args.submission
    try:
        raw = (
            path.read_text()
            if path.is_file() and not path.is_symlink() and path.stat().st_size <= 4096
            else ""
        )
    except (OSError, UnicodeError):
        raw = ""
    result = grade(json.loads(args.reference.read_bytes(), object_pairs_hook=unique_json), raw)
    args.logs.mkdir(parents=True, exist_ok=True)
    (args.logs / "score.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    (args.logs / "reward.txt").write_text(f"{result['score']:.10f}\n")


if __name__ == "__main__":
    main()
