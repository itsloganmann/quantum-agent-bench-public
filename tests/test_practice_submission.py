"""Exercise the parsers shipped inside the standalone Harbor practice tasks."""

import json
import runpy
from pathlib import Path

import pytest

TASKS = Path(__file__).resolve().parents[1] / "tasks"
PACKAGES = sorted(TASKS.glob("*-operating-windows-v2"))


@pytest.mark.parametrize("package", PACKAGES, ids=lambda package: package.name)
@pytest.mark.parametrize("token", ["NaN", "Infinity", "-Infinity"])
def test_non_json_constants_invalidate_every_window(package, token):
    grade = runpy.run_path(str(package / "tests/score.py"))["grade"]
    reference = {
        f"W{i:02}": {"changed": False, "successes": {"hold": 8, "a": 7}, "trials": 10}
        for i in range(1, 9)
    }
    submission = {key: ["hold", "no change"] for key in reference}
    # The same text in a quoted explanation is valid JSON.
    submission["W08"] = ["hold", token]
    raw = json.dumps(submission)
    assert grade(reference, raw)["score"] == pytest.approx(0.8)

    result = grade(reference, raw.replace(json.dumps(token), token))
    assert result["submission_error"] == "invalid JSON or duplicate key"
    assert result["score"] == 0
    assert all(row["score"] == 0 for row in result["cases"])
