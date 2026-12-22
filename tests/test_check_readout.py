"""Exercise the public replay check with synthetic reports and fixed stdout."""

import json
import subprocess

import pytest

from scripts import check_readout


@pytest.fixture
def report(monkeypatch):
    result = subprocess.CompletedProcess([], 0, stdout="0.5000\n")
    monkeypatch.setattr(check_readout.subprocess, "run", lambda *args, **kwargs: result)
    seeds = [4001, 4004, 4006, 4009, 4016, 4017, 4018, 4019]
    return {
        "score": 0.5,
        "summary": {
            "score": 0.5,
            "tier": "hard",
            "rubric": "readout_drift/rubric-v1",
            "errors": 0,
            "n_fix": 3,
            "n_diagnosis_only": 1,
            "n_control": 4,
            "miss_rate": 1.0,
            "false_alarm_rate": 0.0,
        },
        "instances": [
            {
                "seed": seed,
                "rule": rule,
                "changed": False,
                "reported": {},
                "rubric": check_readout.expected_rubric(rule),
                "score": float(rule == "control"),
                "runtime_s": 0.1,
            }
            for seed, rule in zip(seeds, check_readout.RULES, strict=True)
        ],
    }


def test_replay_accepts_extra_summary_metadata(tmp_path, report):
    report["summary"]["extra"] = "metadata"
    dest = tmp_path / "report.json"
    dest.write_text(json.dumps(report))
    assert check_readout.check(dest)["summary"] == report["summary"]


@pytest.mark.parametrize("error", ["solver failed", ""])
def test_zero_errors_requires_every_case_to_be_error_free(tmp_path, report, error):
    report["instances"][-1]["error"] = error
    dest = tmp_path / "report.json"
    dest.write_text(json.dumps(report))
    with pytest.raises(RuntimeError, match="Public reference replay"):
        check_readout.check(dest)


@pytest.mark.parametrize("field", ["score", "errors", "seed"])
def test_replay_rejects_duplicate_fields(tmp_path, report, field):
    # Put the expected value last so a permissive JSON reader would hide the conflict.
    key = json.dumps(field) + ":"
    dest = tmp_path / "report.json"
    dest.write_text(json.dumps(report).replace(key, f"{key} -1, {key}", 1))
    with pytest.raises(RuntimeError, match="Duplicate"):
        check_readout.check(dest)


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("score", 0.50001),  # Still prints 0.5000.
        ("summary.score", 0.25),
        ("summary.n_fix", 4),
        ("summary.n_diagnosis_only", 0),
        ("summary.n_control", 3),
        ("summary.miss_rate", 0.0),
        ("summary.false_alarm_rate", 0.5),
        ("summary.errors", False),
        ("summary.tier", "standard"),
        ("summary.rubric", None),
    ],
)
def test_replay_rejects_inconsistent_report(tmp_path, report, field, value):
    target = report["summary"] if field.startswith("summary.") else report
    key = field.split(".")[-1]
    if value is None:
        del target[key]
    else:
        target[key] = value
    dest = tmp_path / "report.json"
    dest.write_text(json.dumps(report))
    with pytest.raises(RuntimeError, match="Public reference replay"):
        check_readout.check(dest)


@pytest.mark.parametrize(("index", "value"), [(0, False), (4, True)])
def test_replay_rejects_boolean_case_scores(tmp_path, report, index, value):
    report["instances"][index]["score"] = value
    dest = tmp_path / "report.json"
    dest.write_text(json.dumps(report))
    with pytest.raises(RuntimeError, match="Public reference replay"):
        check_readout.check(dest)


@pytest.mark.parametrize(("key", "value"), [("v", True), ("w", False), ("gate", 1)])
def test_replay_distinguishes_rubric_numbers_from_flags(tmp_path, report, key, value):
    report["instances"][0]["rubric"]["valid_answer"][key] = value
    dest = tmp_path / "report.json"
    dest.write_text(json.dumps(report))
    with pytest.raises(RuntimeError, match="Public reference replay"):
        check_readout.check(dest)
