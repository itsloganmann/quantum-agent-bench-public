"""Generate independent cases for the retained calibration probes."""

from __future__ import annotations

import hashlib
import itertools
import json
import math

import numpy as np
import stim

PULSES = {
    "hold": (0.0, 0.0),
    "up": (0.15, 0),
    "down": (-0.15, 0),
    "left": (0, 0.15),
    "right": (0, -0.15),
}
REPETITIONS = 4096
PATTERNS = tuple("".join(map(str, row)) for row in itertools.product((0, 1), repeat=3))
CASES = 16


def rng(seed, suffix):
    digest = hashlib.sha256(f"{seed}/{suffix}".encode()).digest()
    return np.random.default_rng(int.from_bytes(digest[:8], "big"))


def rate(samples):
    return np.count_nonzero(samples) / len(samples)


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


CONSTRUCTORS = {
    "detector-transfer-v4": detector_transfer,
    "pulse-retune-v4": pulse_retune,
}
TASKS = tuple(CONSTRUCTORS)


def generate(task, seed):
    if task not in CONSTRUCTORS:
        raise ValueError(f"Unknown probe: {task}")
    construct = CONSTRUCTORS[task]
    visible, private = construct(rng(seed, task + "/calibration"), rng(seed, task + "/grading"))
    if construct is pulse_retune:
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
