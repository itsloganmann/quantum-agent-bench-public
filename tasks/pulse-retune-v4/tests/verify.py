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
    failure = None
    try:
        answers = json.loads(raw, object_pairs_hook=unique)
    except RecursionError:
        answers = None
        failure = "JSON nesting too deep"
    except ValueError:
        answers = None
        failure = "invalid JSON or duplicate key"
    expected = reference["cases"]
    rows = []
    if not isinstance(answers, dict):
        failure = failure or "expected a JSON object"
    elif not answers.keys() <= expected.keys():
        failure = "unexpected top-level key"
    envelope = failure is None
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
        "submission_error": failure,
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
        if path.is_symlink() or not path.is_file():
            failure = "missing or nonregular submission"
        elif path.stat().st_size > 4096:
            failure = "submission exceeds 4096 bytes"
        else:
            raw = path.read_text(encoding="utf-8")
            failure = None
    except (OSError, UnicodeError):
        failure = "unreadable submission"
    if failure:
        raw = ""
    reference = json.loads(args.reference.read_bytes(), object_pairs_hook=unique)
    score = grade(reference, raw)
    if failure:
        score["submission_error"] = failure
    args.logs.mkdir(parents=True, exist_ok=True)
    (args.logs / "score.json").write_text(json.dumps(score, indent=2, allow_nan=False) + "\n")
    (args.logs / "reward.txt").write_text(f"{score['score']:.10f}\n")


if __name__ == "__main__":
    main()
