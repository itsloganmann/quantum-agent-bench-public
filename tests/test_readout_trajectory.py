"""Recount Readout 13 from the public archive, with no saved rows changed."""

import runpy
import subprocess
import sys
from pathlib import Path

import pytest

REVIEW = Path(__file__).resolve().parents[1] / "docs" / "trajectory-review"
CHECK = REVIEW / "check.py"


@pytest.mark.parametrize(
    ("defect", "reason"),
    [
        ("swap", "Q2206"),
        ("tie", "Q2206"),
        ("baseline", "Q2187"),
        ("difference", "Q2186"),
        ("diagnosis", "Q2229"),
    ],
)
def test_readout_examples_must_follow_from_rows(defect, reason):
    audit = runpy.run_path(str(CHECK))
    tables = [
        audit["read"](REVIEW / (name + ".csv"), name + ".csv")
        for name in ("attempts", "events", "checks", "readout-13", "commitments")
    ]
    # After hash verification, preserve every aggregate checked in the old report.
    rows = {r["id"]: r for r in tables[3]}
    if defect == "swap":
        a, b = rows["Q2192"], rows["Q2206"]
        a["submitted_error"], b["submitted_error"] = b["submitted_error"], a["submitted_error"]
    elif defect == "tie":
        rows["Q2206"]["submitted_error"] = rows["Q2206"]["installed_error"]
    elif defect == "baseline":
        rows["Q2187"]["installed_error"] = "0.042"
    elif defect == "difference":
        rows["Q2186"]["submitted_error"] = "0.04125"
    else:
        # Each row still has one failed decision. The case it failed has changed.
        a, b = rows["Q2229"], rows["Q2187"]
        for key in ("false_alarm", "missed_shift"):
            a[key], b[key] = b[key], a[key]
    with pytest.raises(ValueError, match=reason):
        audit["verify"](audit["read"](audit["MATRIX"]), *tables)


@pytest.mark.parametrize(
    ("cell", "delta"), [("Q2186", "-0.0375"), ("Q2206", "+0.0458"), ("Q2229", "-0.0333")]
)
def test_report_separates_change_decisions_from_assignment_error(cell, delta):
    result = subprocess.run(
        [sys.executable, str(CHECK), cell], check=True, text=True, capture_output=True
    ).stdout
    assert "17 lower, 0 tied, 1 higher" in result
    assert "8 lower, 0 tied, 0 higher" in result
    assert "Both correct: 6/26" in result
    assert f"{cell} stable assignment error changed by {delta} percentage points" in result
