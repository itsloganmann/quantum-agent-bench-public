"""Prototype independent engineering cases for the five revised showcase tasks."""

from __future__ import annotations

import hashlib
import itertools
import json
import math

import numpy as np
import stim

TASKS = (
    "pulse-budget-v4",
    "detector-transfer-v4",
    "readout-window-v3",
    "pulse-retune-v4",
    "pqc-migration-v5",
)
ARMS = ("a", "b", "c")
PULSES = {
    "hold": (0.0, 0.0),
    "up": (0.15, 0),
    "down": (-0.15, 0),
    "left": (0, 0.15),
    "right": (0, -0.15),
}
REPETITIONS = 4096
CALIBRATION_RUNS = 64
PATTERNS = tuple("".join(map(str, row)) for row in itertools.product((0, 1), repeat=3))
CASES = 16


def rng(seed, suffix):
    digest = hashlib.sha256(f"{seed}/{suffix}".encode()).digest()
    return np.random.default_rng(int.from_bytes(digest[:8], "big"))


def rate(samples):
    return np.count_nonzero(samples) / len(samples)


def pulse_budget(data, verify):
    visible, held_out = {}, {}
    for i in range(1, CASES + 1):
        ranking = data.permutation(3)
        time_cost = (94.5, 96.5, 86.5)
        fidelity = (0.931, 0.906, 0.865)
        modes = {}
        for arm, choice in zip(ARMS, ranking, strict=True):
            delay_ms = time_cost[choice]
            success = fidelity[choice]

            def trials(gen, n, delay_ms=delay_ms, success=success):
                latency = gen.normal(delay_ms, 12, n)
                passing = gen.binomial(64, success, n)
                return (latency <= 100) & (passing >= 55)

            probes = trials(data, CALIBRATION_RUNS)
            modes[arm] = {
                "mean_ms": delay_ms,
                "ideal_fidelity": success,
                "joint_probe_successes": int(np.count_nonzero(probes)),
                "probe_trials": CALIBRATION_RUNS,
            }
            gains = rate(trials(verify, REPETITIONS))
            held_out.setdefault(f"B{i:02}", {})[arm] = gains
        visible[f"B{i:02}"] = modes
    return visible, held_out


def detector_transfer(data, verify):
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        distance=3,
        rounds=3,
        after_clifford_depolarization=0.025,
        before_measure_flip_probability=0.03,
    )
    visible, held_out = {}, {}
    neighborhoods = ((1, (5, 13, 6)), (3, (7, 15, 23)), (4, (12, 5, 1)), (16, (8, 20, 17)))
    for i, (target, remaining) in enumerate(neighborhoods, 1):
        train = circuit.compile_detector_sampler(seed=int(data.integers(1, 2**32))).sample(80000)
        test = circuit.compile_detector_sampler(seed=int(verify.integers(1, 2**32))).sample(80000)
        layout = data.permutation(len(remaining))
        xor = int(data.integers(8))

        def buckets(block, target=target, remaining=remaining, layout=layout, xor=xor):
            labels = block[:, target].astype(np.int64)
            wire = (
                sum(
                    block[:, remaining[src]].astype(np.int64) << (2 - dst)
                    for dst, src in enumerate(layout)
                )
                ^ xor
            )
            return np.bincount(labels * 8 + wire, minlength=16).reshape(2, 8)

        training, evaluation = buckets(train), buckets(test)
        fresh = evaluation / evaluation.sum(axis=1, keepdims=True)
        visible[f"D{i}"] = {
            str(label): {symbol: int(training[label, j]) for j, symbol in enumerate(PATTERNS)}
            for label in (0, 1)
        }
        for j, symbol in enumerate(PATTERNS):
            weight = float(fresh[:, j].sum()) / len(neighborhoods) / 2
            reward = [float(fresh[c, j]) / float(fresh[:, j].sum()) for c in (0, 1)]
            held_out[f"D{i}{symbol}"] = {
                "rewards": dict(zip(("0", "1"), reward, strict=True)),
                "weight": weight,
            }
    return visible, held_out


def readout_window(data, verify):
    visible, held_out = {}, {}
    for i in range(1, CASES + 1):
        midpoint = float(data.uniform(-0.75, 0.75))
        offset = float(data.choice([-1, 1])) * 0.32
        spread = float(data.uniform(0.9, 1.1))
        probes = data.normal(
            [midpoint - 0.45 * spread, midpoint + 0.45 * spread], spread, (CALIBRATION_RUNS, 2)
        )
        options = dict(zip(ARMS, sorted((0.0, midpoint + offset, midpoint - offset)), strict=True))
        labels = verify.normal(
            [midpoint - 0.45 * spread, midpoint + 0.45 * spread], spread, (REPETITIONS, 2)
        )
        visible[f"R{i:02}"] = {
            "calibration_means": list(np.round(probes.mean(axis=0), 4)),
            "pooled_noise": round(spread, 4),
            "thresholds": {key: round(v, 4) for key, v in options.items()},
        }
        held_out[f"R{i:02}"] = {
            arm: (rate(labels[:, 0] < t) + rate(labels[:, 1] >= t)) / 2
            for arm, t in visible[f"R{i:02}"]["thresholds"].items()
        }
    return visible, held_out


def pulse_retune(data, verify):
    visible, held_out = {}, {}
    for i in range(1, CASES + 1):
        optimum = data.choice(np.array(list(PULSES.values())), axis=0)
        residual = -optimum + data.normal(0.0, 0.014, 2)
        noise = 0.10
        probes = data.normal(residual, noise, (16, 2))
        draws = verify.normal(residual, noise, (REPETITIONS, 2))
        best_threshold = 0.99625
        visible[f"T{i:02}"] = {
            "signed_noise_samples": np.round(probes, 4).tolist(),
            "adjustments": PULSES,
            "minimum_gate_fidelity": best_threshold,
        }
        held_out[f"T{i:02}"] = {
            arm: rate(
                1 - (2 / 3) * np.sin(np.linalg.norm(draws + delta, axis=1) / 2) ** 2
                >= best_threshold
            )
            for arm, delta in PULSES.items()
        }
    return visible, held_out


def migration(data, verify):
    visible, held_out = {}, {}
    for i in range(1, CASES + 1):
        role = "transport" if i % 2 else "artifact"
        standard = "203" if role == "transport" else "204"
        preferred, backup, decoy = data.permutation(ARMS)
        probabilities = {preferred: 0.667, backup: 0.46, decoy: 0.83}
        standards = {
            preferred: standard,
            backup: standard,
            decoy: "204" if role == "transport" else "203",
        }
        n = 40
        window = {}
        result = {}
        for arm, p in probabilities.items():
            # Simulated operational readiness, not a claim about a cryptographic algorithm.
            outcome = data.binomial(n, p)
            window[str(arm)] = {
                "declared_standard": standards[arm],
                "same_version_pair": bool(arm != decoy or i % 3 == 0),
                "ready_rehearsals": int(outcome),
                "total_rehearsals": n,
            }
            result[str(arm)] = (
                float(verify.binomial(REPETITIONS, p) / REPETITIONS) if arm != decoy else 0
            )
        visible[f"P{i:02}"] = {"service_role": role, "schedules": window}
        held_out[f"P{i:02}"] = result
    return visible, held_out


def generate(task, seed):
    index = TASKS.index(task)
    construct = (pulse_budget, detector_transfer, readout_window, pulse_retune, migration)[index]
    visible, private = construct(rng(seed, task + "/calibration"), rng(seed, task + "/grading"))
    if index != 1:
        weight = 1 / len(private)
        private = {key: {"rewards": score, "weight": weight} for key, score in private.items()}
    if any(
        not math.isfinite(value) for case in private.values() for value in case["rewards"].values()
    ):
        raise ValueError("Every independent reward must be finite")
    if not math.isclose(math.fsum(case["weight"] for case in private.values()), 1):
        raise ValueError("The case weights do not sum to one")
    return {"task": task, "cases": visible}, {"task": task, "cases": private}


if __name__ == "__main__":
    results = {}
    for task in TASKS:
        public, reference = generate(task, "showcase-prospective-development")
        rows = reference["cases"]
        empirical_limit = math.fsum(
            case["weight"] * max(case["rewards"].values()) for case in rows.values()
        )
        results[task] = empirical_limit
    print(json.dumps(results, indent=2))
