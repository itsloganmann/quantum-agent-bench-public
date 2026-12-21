"""The current probe export must contain only the two archived practice versions."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from integrations.harbor.followup.band import fixtures

BAND = Path(fixtures.__file__).parent
ARCHIVED = {"detector-transfer-v4": 32, "pulse-retune-v4": 16}


@pytest.mark.parametrize("task", ["pulse-budget-v4", "readout-window-v3", "pqc-migration-v5"])
def test_retired_versions_are_unavailable(task):
    with pytest.raises(ValueError, match="Unknown probe"):
        fixtures.generate(task, "development")


def test_current_export(tmp_path):
    assert {p.parent.name for p in (BAND / "tasks").glob("*/task.toml")} == ARCHIVED.keys()
    seed = tmp_path / "seed"
    seed.write_text("ab" * 32)
    output = tmp_path / "export"
    subprocess.run(
        [
            sys.executable,
            "-B",
            str(BAND / "export.py"),
            "--split",
            "development",
            "--seed-file",
            str(seed),
            "--output",
            str(output),
        ],
        check=True,
    )
    manifest = json.loads((output / "manifest.json").read_text())["tasks"]
    assert json.loads((output / "manifest.json").read_text())["ranked"] is False
    denied = subprocess.run(
        [
            sys.executable,
            "-B",
            str(BAND / "export.py"),
            "--split",
            "evaluation",
            "--seed-file",
            str(seed),
            "--output",
            str(tmp_path / "official"),
        ],
        capture_output=True,
    )
    assert denied.returncode == 2 and not (tmp_path / "official").exists()
    assert manifest.keys() == ARCHIVED.keys()
    assert {p.name for p in (output / "tasks").iterdir()} == ARCHIVED.keys()
    for name, count in ARCHIVED.items():
        task = output / "tasks" / name
        ref = json.loads((task / "tests/private/reference.json").read_text())
        assert len(ref["cases"]) == count
        assert sum(case["weight"] for case in ref["cases"].values()) == pytest.approx(1)
        assert 0 == manifest[name]["empty_score"] < manifest[name]["best_observed_score"] <= 1
