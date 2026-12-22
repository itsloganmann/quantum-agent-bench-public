from __future__ import annotations

import importlib.util
import json
import runpy
import subprocess
import sys
import tomllib
from pathlib import Path

import numpy as np
import pytest
from scipy.linalg import expm

SOURCE = Path(__file__).resolve().parents[1] / "integrations/harbor/followup/operating_windows"


def load(name):
    spec = importlib.util.spec_from_file_location(
        f"operating_windows_{name}", SOURCE / f"{name}.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fixtures = load("fixtures")
score = load("score")


def test_pulse_fidelity_matches_matrix_simulation():
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    residuals = np.array([[0, 0, 0], [-np.pi, 0, 0], [0.25, 0.19, -0.14], [-0.53, 0.48, 0.18]])
    actual = fixtures.gate_fidelity(residuals)
    for observed, (dx, dy, dz) in zip(actual, residuals, strict=True):
        gate = expm(-0.5j * ((np.pi + dx) * x + dy * y + dz * z))
        relative = x @ gate
        states = (
            [1, 0],
            [0, 1],
            np.array([1, 1]) / np.sqrt(2),
            np.array([1, -1]) / np.sqrt(2),
            np.array([1, 1j]) / np.sqrt(2),
            np.array([1, -1j]) / np.sqrt(2),
        )
        expected = np.mean([abs(np.vdot(state, relative @ state)) ** 2 for state in states])
        assert observed == pytest.approx(expected, abs=1e-12)


@pytest.mark.parametrize("task", fixtures.TASKS)
def test_separate_windows_base_rates_and_actions(task):
    instruction, visible, truth = fixtures.generate(task, "test/development")
    _, other_visible, other_truth = fixtures.generate(task, "test/evaluation")
    assert fixtures.generate(task, "test/development") == (instruction, visible, truth)
    assert visible != other_visible and truth != other_truth
    assert len(visible["windows"]) == len(truth) == 8
    assert len(truth) == sum(row["trials"] > 0 for row in truth.values())
    rates = fixtures.reference_scores(truth)
    assert rates["minimum_drift_gain"] >= 0.20
    assert 0.62 <= rates["known_method"] <= rates["best_per_window"] < 0.785
    assert rates["nominal"] < rates["known_method"]
    best = {
        window: [max(row["successes"], key=row["successes"].get), "example"]
        for window, row in truth.items()
    }
    nominal = {window: ["hold", "example"] for window in truth}
    assert score.grade(truth, json.dumps(best))["score"] == pytest.approx(rates["best_per_window"])
    assert score.grade(truth, json.dumps(nominal))["score"] == pytest.approx(rates["nominal"])
    assert score.grade(truth, "{}")["score"] == 0


@pytest.mark.parametrize("task", fixtures.TASKS)
def test_practice_pair_matches_public_generator(task):
    """The two images must build observations and answers for the same practice case."""
    package = Path(__file__).resolve().parents[1] / "tasks" / f"{task}-operating-windows-v2"
    agent = package / "environment"
    verifier = package / "tests"
    seed = "practice/harbor-v1"

    # Inspect the build instructions without running commands from a Dockerfile.
    for directory, index in ((agent, 0), (verifier, 1)):
        lines = (directory / "Dockerfile").read_text().splitlines()
        calls = [line for line in lines if line.startswith("RUN ") and "generate(" in line]
        assert len(calls) == 1
        assert f'generate("{task}", "{seed}")[{index}]' in calls[0]

    simulator = agent / "simulator.py"
    assert simulator.read_bytes() == (verifier / "simulator.py").read_bytes()
    generate = runpy.run_path(str(simulator))["generate"]
    _, observations, reference = fixtures.generate(task, seed)
    assert generate(task, seed) == (observations, reference)


def test_grader_attributes_the_observed_loss_without_changing_credit():
    truth = {
        "W01": {"changed": True, "successes": {"hold": 24, "a": 72}, "trials": 100},
        "W02": {"changed": False, "successes": {"hold": 75, "a": 60}, "trials": 100},
    }
    result = score.grade(truth, '{"W01":["hold","guard"],"W02":["a","drift"]}')
    assert result["score"] == pytest.approx(0.42)
    first, second = result["cases"]
    assert first["taxonomy"][-1] == "Kept the nominal setting after drift"
    assert second["taxonomy"][-1] == "Changed an adequate nominal setting"
    assert first["best_available_correct"] - first["correct"] == 48
    assert score.grade(truth, '{"W01":["a","x"],"W01":["hold","y"]}')["score"] == 0
    assert score.grade(truth, '{"W01":[[],"x"],"W02":["x","y"]}')["score"] == 0


def test_harbor_export_keeps_test_outcomes_out_of_agent_environment(tmp_path):
    seed = tmp_path / "seed"
    seed.write_text("a1" * 32)
    bundle = tmp_path / "bundle"
    subprocess.run(
        [
            sys.executable,
            str(SOURCE / "export.py"),
            "--seed-file",
            str(seed),
            "--output",
            str(bundle),
            "--task",
            "readout-01",
        ],
        check=True,
    )
    task = bundle / "readout-01-operating-windows-v2"
    assert json.loads((bundle / "scope.json").read_bytes()) == {"role":"practice", "ranked": False}
    config = tomllib.loads((task / "task.toml").read_text())
    assert config["verifier"]["environment_mode"] == "separate"
    assert {p.name for p in (task / "environment").iterdir()} == {
        "Dockerfile",
        "docker-compose.yaml",
        "observations.json",
    }
    assert "network_mode: none" in (task / "tests" / "docker-compose.yaml").read_text()
    private = json.loads((task / "tests/private/reference.json").read_bytes())
    answer = (task / "solution/answer.json").read_text()
    expected = json.loads((bundle / "reference-rewards.json").read_bytes())["readout-01"]
    assert score.grade(private, answer)["score"] == pytest.approx(expected)
