from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

TASK = "hardware-readout-v1"
PATTERNS = tuple("".join(bits) for bits in itertools.product("01", repeat=3))
PREPARATIONS = ("0", "1")


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def load_counts(value):
    if not isinstance(value, dict) or set(value) != set(PREPARATIONS):
        raise ValueError("Expected counts keyed by the two intended preparation labels")
    for row in value.values():
        if (
            not isinstance(row, dict)
            or set(row) != set(PATTERNS)
            or any(type(count) is not int or count < 0 for count in row.values())
            or sum(row.values()) == 0
        ):
            raise ValueError("Expected a nonempty distribution over the eight patterns")
    return value


def calibrated_lookup(calibration):
    counts = load_counts(calibration)
    n0, n1 = (sum(counts[label].values()) for label in PREPARATIONS)
    return {
        pattern: (
            int(counts["1"][pattern] * n0 > counts["0"][pattern] * n1)
            if counts["1"][pattern] * n0 != counts["0"][pattern] * n1
            else int(pattern[0])
        )
        for pattern in PATTERNS
    }


def grade(reference, raw):
    if reference["task"] != TASK:
        raise ValueError("Wrong verifier task")
    counts = load_counts(reference["counts"])
    n0, n1 = (sum(counts[label].values()) for label in PREPARATIONS)
    try:
        answer = json.loads(raw, object_pairs_hook=unique_object)
    except (ValueError, RecursionError):
        answer = None
    if (
        not isinstance(answer, dict)
        or set(answer) != set(PATTERNS)
        or any(type(x) is not int or x not in (0, 1) for x in answer.values())
    ):
        return {
            "task": TASK,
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

    rows, mistakes = [], [0, 0]
    for pattern in PATTERNS:
        conditional = [counts["0"][pattern] / n0, counts["1"][pattern] / n1]
        weight = sum(conditional) / 2
        value = conditional[answer[pattern]] / (2 * weight) if weight else None
        mistakes[1 - answer[pattern]] += counts[str(1 - answer[pattern])][pattern]
        rows.append(
            {
                "case": pattern,
                "score": 0.0 if value is None else weight * value,
                "rubric": {}
                if value is None
                else {
                    "held_out_assignment": {"v": value, "w": weight, "field": "/" + pattern},
                },
                "submitted_label": answer[pattern],
                "pattern_overlap_loss": min(conditional) / 2,
                "loss_above_best_pattern_label": (max(conditional) - conditional[answer[pattern]])
                / 2,
                "held_out_counts": {label: counts[label][pattern] for label in PREPARATIONS},
            }
        )
    score = 1 - (mistakes[0] / n0 + mistakes[1] / n1) / 2
    return {
        "task": TASK,
        "score": score,
        "valid_submission": True,
        "cases": rows,
        "errors_by_preparation": dict(zip(PREPARATIONS, mistakes, strict=True)),
        "shots_by_preparation": dict(zip(PREPARATIONS, (n0, n1), strict=True)),
    }


def main():
    parser = argparse.ArgumentParser(description="Grade a sealed readout submission")
    parser.add_argument("reference", type=Path)
    parser.add_argument("submission", type=Path)
    parser.add_argument("logs", type=Path)
    args = parser.parse_args()
    try:
        submission = args.submission
        raw = (
            submission.read_text()
            if submission.is_file()
            and not submission.is_symlink()
            and submission.stat().st_size <= 4096
            else ""
        )
    except (OSError, UnicodeError):
        raw = ""
    result = grade(json.loads(args.reference.read_bytes(), object_pairs_hook=unique_object), raw)
    args.logs.mkdir(parents=True, exist_ok=True)
    (args.logs / "score.json").write_text(json.dumps(result, indent=2) + "\n")
    (args.logs / "reward.txt").write_text(f"{result['score']:.10f}\n")


if __name__ == "__main__":
    main()
