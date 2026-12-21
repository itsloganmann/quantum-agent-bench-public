"""Offline comparisons require the same ordered data and canonical scorer outputs."""

import numpy as np
import pytest

from qec_drift.agent import causal


def receipt(predictions):
    data = causal.paired(
        predictions, [1, 0, 1], {"ordinary": [0, 1, 1]}, detections=np.eye(3, dtype=bool)
    )
    return {"protocol": causal.PROTOCOL, "paired": data}


def test_savings_relative_to_reference():
    a = receipt([1, 0, 1])
    b = receipt([0, 1, 1])
    assert causal.compare_runs(a, b) == {"shots": 3, "net_saved": 2, "same_predictions": False}
    assert causal.compare_runs(b, a)["net_saved"] == -2
    assert causal.compare_runs(b, b)["same_predictions"] is True
    b["paired"]["errors"] = 1
    with pytest.raises(ValueError, match="Inconsistent counts"):
        causal.compare_runs(b, receipt([0, 1, 1]))


@pytest.mark.parametrize("key", ["batch_sha256", "prediction_sha256"])
@pytest.mark.parametrize("bad", ["a" * 63, "a" * 65, "g" * 64, "a" * 64 + "\n", 42, [], None])
def test_malformed_digest_never_proves_a_match(key, bad):
    a = receipt([1, 0, 1])
    a["paired"][key] = bad
    with pytest.raises(ValueError, match="Missing causal evidence"):
        causal.compare_runs(a, a)


@pytest.mark.parametrize(
    "key,bad",
    [
        ("shots", 0),
        ("shots", True),
        ("errors", -1),
        ("errors", 4),
        ("errors", False),
        ("batch_sha256", "0" * 64),
        ("shots", 4),
    ],
)
def test_reject_missing_or_inconsistent_comparison(key, bad):
    a = receipt([1, 0, 1])
    b = receipt([0, 0, 1])
    b["paired"][key] = bad
    with pytest.raises(ValueError):
        causal.compare_runs(a, b)


def test_error_count_cannot_reverse_a_result_against_the_paired_breakdown():
    a, b = receipt([1, 0, 1]), receipt([0, 1, 1])
    a["paired"]["errors"] = 3  # Detail still records two fixes and no new errors.
    for candidate, reference in ((a, b), (b, a)):
        with pytest.raises(ValueError, match="Inconsistent counts"):
            causal.compare_runs(candidate, reference)


@pytest.mark.parametrize("bad", [None, False, 0.5, float("nan"), "0"])
def test_reject_invalid_reported_rate(bad):
    a = receipt([1, 0, 1])
    a["paired"]["error_rate"] = bad
    with pytest.raises(ValueError):
        causal.compare_runs(a, a)


@pytest.mark.parametrize("bad", [None, {}, [], {"other": None}, {"other": {}}])
def test_require_paired_evidence(bad):
    a = receipt([1, 0, 1])
    a["paired"]["comparisons"] = bad
    with pytest.raises(ValueError):
        causal.compare_runs(a, a)


@pytest.mark.parametrize(
    "changes",
    [
        {"errors": 1},
        {"fixed": 1},
        {"introduced": 1},
        {"net_saved": -2},
        {"disagreements": 0},
        {"identical_predictions": True},
        {"introduced": False},
        {"fixed": 2.0},
        {"identical_predictions": 0},
        # Totals balance, but the implied joint counts would be negative.
        {"fixed": 3, "introduced": 1, "disagreements": 4},
        {"fixed": 1, "introduced": -1, "disagreements": 0, "identical_predictions": True},
    ],
)
def test_validate_every_comparator(changes):
    a = receipt([1, 0, 1])
    comparisons = a["paired"]["comparisons"]
    comparisons["second"] = {**comparisons["ordinary"], **changes}
    with pytest.raises(ValueError):
        causal.compare_runs(a, a)


@pytest.mark.parametrize("bits", [[1, 0, 1], [0, 1, 0]])
def test_all_correct_or_all_wrong_determines_binary_predictions(bits):
    a, b = receipt(bits), receipt(bits)
    b["paired"]["prediction_sha256"] = "9" * 64
    with pytest.raises(ValueError):
        causal.compare_runs(a, b)


def test_valid_tie_can_have_different_predictions():
    a, b = receipt([1, 1, 1]), receipt([0, 0, 1])
    a["paired"]["error_rate"] = 1 / 3
    assert causal.compare_runs(a, b) == {"shots": 3, "net_saved": 0, "same_predictions": False}
