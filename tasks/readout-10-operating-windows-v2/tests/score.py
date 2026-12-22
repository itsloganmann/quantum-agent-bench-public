"""Score one submitted calibration policy without using its written explanation."""

from __future__ import annotations

import json
import math


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate submission keys")
    return result


def reject_constant(token):
    raise ValueError(f"Invalid JSON constant: {token}")


def grade(reference, raw):
    failure = None
    try:
        answers = json.loads(raw, object_pairs_hook=unique, parse_constant=reject_constant)
    except RecursionError:
        answers = None
        failure = "JSON nesting too deep"
    except ValueError:
        answers = None
        failure = "invalid JSON or duplicate key"
    rows = []
    if not isinstance(answers, dict):
        failure = failure or "expected a JSON object"
    elif not answers.keys() <= reference.keys():
        failure = "unexpected top-level key"
    envelope = failure is None
    for case, evidence in reference.items():
        outcomes, trials = evidence["successes"], evidence["trials"]
        decision = answers.get(case) if envelope else None
        choice = decision[0] if isinstance(decision, list) and len(decision) == 2 else None
        valid = isinstance(choice, str) and choice in outcomes
        correct = outcomes[choice] if valid else 0
        best = max(outcomes.values())
        score = correct / trials
        if not valid:
            taxonomy = ["Submission", "Validation", failure or "Missing or invalid option"]
        elif correct == best:
            taxonomy = [
                "Held-out performance",
                "Operating variability",
                "Errors under best available policy",
            ]
        elif choice == "hold" and evidence["changed"]:
            taxonomy = ["Repair", "Policy selection", "Kept the nominal setting after drift"]
        elif not evidence["changed"] and outcomes["hold"] == best:
            taxonomy = ["Repair", "Policy selection", "Changed an adequate nominal setting"]
        else:
            taxonomy = ["Repair", "Policy selection", "Selected a lower-scoring setting"]
        check = "heldout_outcome" if valid else "schema"
        rows.append(
            {
                "case": case,
                "score": score,
                "choice": choice,
                "correct": correct,
                "trials": trials,
                "best_available_correct": best,
                "taxonomy": taxonomy,
                "rubric": {check: {"v": score, "w": 1.0, "field": "/" + case}},
            }
        )
    return {
        "submission_error": failure,
        "score": math.fsum(row["score"] for row in rows) / len(rows),
        "cases": rows,
    }
