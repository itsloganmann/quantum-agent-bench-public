"""Grade submitted engineering policies against independent outcomes."""

from __future__ import annotations

import json
import math


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate submission keys")
    return result


def grade(reference, raw):
    try:
        answers = json.loads(raw, object_pairs_hook=unique)
    except (ValueError, RecursionError):
        answers = None
    expected = reference["cases"]
    rows = []
    envelope = isinstance(answers, dict) and answers.keys() <= expected.keys()
    for case, reference_row in expected.items():
        options = reference_row["rewards"]
        weight = reference_row["weight"]
        answer = answers.get(case) if envelope else None
        valid = isinstance(answer, str) and answer in options
        reward = options[answer] if valid else 0
        best = max(options.values())
        check = "heldout_outcome" if valid else "schema"
        rows.append(
            {
                "case": case,
                "score": reward,
                "weight_in_task": weight,
                "rubric": {check: {"v": reward, "w": 1.0, "field": "/" + case}},
                "observed_outcome_limit": best,
                "loss_above_empirical_best": weight * (best - reward),
            }
        )
    return {
        "task": reference["task"],
        "score": math.fsum(row["score"] * row["weight_in_task"] for row in rows),
        "cases": rows,
    }


def main():
    import argparse
    from pathlib import Path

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
    reference = json.loads(args.reference.read_bytes(), object_pairs_hook=unique)
    score = grade(reference, raw)
    args.logs.mkdir(parents=True, exist_ok=True)
    (args.logs / "score.json").write_text(json.dumps(score, indent=2, allow_nan=False) + "\n")
    (args.logs / "reward.txt").write_text(f"{score['score']:.10f}\n")


if __name__ == "__main__":
    main()
