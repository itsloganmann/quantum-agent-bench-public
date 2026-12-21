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
