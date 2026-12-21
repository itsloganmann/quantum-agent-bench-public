"""Exercise the offline checker with only the public archive and in-memory changes."""

import contextlib
import io
import runpy
import subprocess
import sys
from pathlib import Path

import pytest

REVIEW = Path(__file__).resolve().parents[1] / "docs" / "trajectory-review"
CHECK = REVIEW / "check.py"


def test_linked_error_count_must_explain_score():
    audit = runpy.run_path(str(CHECK))
    tables = {
        name: audit["read"](REVIEW / (name + ".csv"), name + ".csv")
        for name in ("attempts", "events", "checks", "readout-13", "commitments")
    }
    # Mutate the parsed rows after hash verification. The denominator, flags,
    # event counts, score and matrix still agree with the pinned files.
    (row,) = (r for r in tables["checks"] if r["id"] == "Q1356" and r["check"] == "logical_errors")
    assert row["count"] == "353"
    row["count"] = "354"
    with contextlib.redirect_stdout(io.StringIO()), pytest.raises(ValueError, match="Q1356"):
        audit["verify"](audit["read"](audit["MATRIX"]), *tables.values())


def run_check(cell):
    return subprocess.run(
        [sys.executable, str(CHECK), cell], capture_output=True, text=True, check=True
    ).stdout


def test_reference_savings_are_separate_from_the_five_checks():
    result = run_check("Q1356")
    assert "183 passed all five checks" in result
    assert "118 fewer, 1 equal, 64 more" in result
    assert "2 fewer, 0 equal, 85 more" in result
    assert "353 errors in 300000 shots" in result
    assert "ordinary matching (989) = +636" in result
    assert "stronger reference (361) = +8" in result
    assert "stronger reference (52) = +0" in run_check("Q0917")


def test_missing_trajectory_never_infers_an_error_count():
    audit = runpy.run_path(str(CHECK))
    rows = audit["read"](REVIEW / "attempts.csv", "attempts.csv")
    for state in ("unlinked", "unscored", "no_grade"):
        cell = next(
            r["id"]
            for r in rows
            if r["link"] == state and r["task"].startswith("Error correction ")
        )
        assert "Savings against" not in run_check(cell)


def test_ordinary_matching_floor_preserves_negative_savings():
    compare = runpy.run_path(str(CHECK))["decoder_comparison"]
    attempt = {"id": "fixture", "task": "example", "score": "0"}
    refs = {"example": (300000, 20, 15)}
    for errors in (20, 21, 300000):
        assert compare(attempt, (errors, 300000), refs) == (errors, 300000, 20, 15)
    with pytest.raises(ValueError, match="decoder score"):
        compare(attempt, (19, 300000), refs)
    with pytest.raises(ValueError, match="decoder reference"):
        compare(attempt, (20, 299999), refs)
