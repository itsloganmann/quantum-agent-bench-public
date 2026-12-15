"""Generate practice observations and separate reference outcomes."""

import hashlib
import math

import numpy as np

PULSES = {
    "hold": (0.0, 0.0),
    "up": (0.15, 0),
    "down": (-0.15, 0),
    "left": (0, 0.15),
    "right": (0, -0.15),
}

REPETITIONS = 4096

CASES = 16


def rng(seed, suffix):
    digest = hashlib.sha256(f"{seed}/{suffix}".encode()).digest()
    return np.random.default_rng(int.from_bytes(digest[:8], "big"))


def rate(samples):
    return np.count_nonzero(samples) / len(samples)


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


def generate(task, seed):
    if task != "pulse-retune-v4":
        raise ValueError("Wrong probe for this package")
    visible, private = pulse_retune(rng(seed, task + "/calibration"), rng(seed, task + "/grading"))
    weight = 1 / len(private)
    private = {key: {"rewards": score, "weight": weight} for key, score in private.items()}
    if any(
        not math.isfinite(value) for case in private.values() for value in case["rewards"].values()
    ):
        raise ValueError("Every independent reward must be finite")
    if not math.isclose(math.fsum(case["weight"] for case in private.values()), 1):
        raise ValueError("The case weights do not sum to one")
    return {"task": task, "cases": visible}, {"task": task, "cases": private}
