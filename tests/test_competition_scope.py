import pytest
from scripts.competition_scope import inventory, qualification_failure


def test_archive_and_roles():
    data = inventory()
    assert data["roles"] == dict(
        review=27,
        retired=3,
        retire_from_ranking=2,
        hardware_replay=1,
        encoding_check=1,
        practice=18,
    )
    assert sum(r["verified"] for r in data["entries"]) == 1669
    assert not any(r["ranked"] for r in data["entries"])
    for role, n, expected in (
        ("retire_from_ranking", 9, {"65.99", "66.69"}),
        ("hardware_replay", 8, {"65.75"}),
    ):
        rows = [r for r in data["entries"] if r["role"] == role]
        assert all(len(r["high_percent"]) == n and r["tied_at_display_precision"] for r in rows)
        assert {v for r in rows for v in r["high_percent"].values()} == expected
    with pytest.raises(ValueError):
        inventory(b"new")


@pytest.mark.parametrize(
    "value", [None, False, 0, 0.000001, 0.7, 0.699999, 0.77, float("nan"), 0.50000001]
)
def test_ties_thresholds_and_unscored(value):
    assert qualification_failure({"a": 0.50, "b": value}, expected=["a", "b"])
    assert qualification_failure({"a": 0.50}, expected=["a", "b"])
    assert qualification_failure({"a": 0.50, "b": 0.52}, expected=["a", "b"]) is None
