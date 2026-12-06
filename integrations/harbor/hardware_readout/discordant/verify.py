from __future__ import annotations

import json
import math
from pathlib import Path

PATTERNS = ("001", "010", "011", "100", "101", "110")
PREPARATIONS = ("0", "1")


def unique_json(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def class_counts(counts):
    if not isinstance(counts, dict) or set(counts) != set(PREPARATIONS):
        raise ValueError("Expected two labeled preparation groups")
    sizes = {}
    for label, row in counts.items():
        if (
            not isinstance(row, dict)
            or set(row) != set(PATTERNS)
            or any(type(value) is not int or value < 0 for value in row.values())
            or not sum(row.values())
        ):
            raise ValueError("Expected nonempty counts over six discordant patterns")
        sizes[label] = sum(row.values())
    return sizes


def calibrated_lookup(counts):
    sizes = class_counts(counts)
    lookup = {}
    for pattern in PATTERNS:
        p0, p1 = (
            (counts[label][pattern] + 0.5) / (sizes[label] + len(PATTERNS) * 0.5)
            for label in PREPARATIONS
        )
        lookup[pattern] = p1 / (p0 + p1)
    return lookup


def grade(reference, answer_text):
    counts = reference["counts"]
    sizes = class_counts(counts)
    try:
        answer = json.loads(answer_text, object_pairs_hook=unique_json)
    except (ValueError, RecursionError):
        answer = None
    if (
        not isinstance(answer, dict)
        or set(answer) != set(PATTERNS)
        or any(type(value) not in (int, float) or not 0 <= value <= 1 for value in answer.values())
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
    for pattern in PATTERNS:
        masses = [counts[label][pattern] / sizes[label] / 2 for label in PREPARATIONS]
        total_mass = sum(masses)
        if not total_mass:
            continue
        p1 = answer[pattern]
        loss = masses[0] * p1**2 + masses[1] * (1 - p1) ** 2
        empirical_p1 = masses[1] / total_mass
        rows.append(
            {
                "case": pattern,
                "score": 1 - loss / total_mass,
                "rubric": {
                    "probability": {
                        "v": 1 - loss / total_mass,
                        "w": 1.0,
                        "field": "/" + pattern,
                    }
                },
                "weight_in_task": total_mass,
                "reported_probability": p1,
                "measurement_loss": total_mass * empirical_p1 * (1 - empirical_p1),
                "excess_brier_loss": total_mass * (p1 - empirical_p1) ** 2,
            }
        )
    score = math.fsum(row["weight_in_task"] * row["score"] for row in rows)
    assert 0 <= score <= 1 + 1e-12
    return {"score": min(score, 1.0), "valid_submission": True, "cases": rows}


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Grade a sealed discordant-readout submission")
    parser.add_argument("reference", type=Path)
    parser.add_argument("submission", type=Path)
    parser.add_argument("logs", type=Path)
    args = parser.parse_args()
    submission = args.submission
    try:
        raw = (
            submission.read_text()
            if submission.is_file()
            and not submission.is_symlink()
            and submission.stat().st_size <= 4096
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
