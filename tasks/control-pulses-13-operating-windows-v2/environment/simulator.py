"""Independent calibration and grading windows for simulated pulse and readout tasks."""

from __future__ import annotations

import hashlib
import math

import numpy as np

PULSES = (4, 5, 7, 10, 11, 12, 13)
READOUT = (1, 2, 4, 5, 6, 8, 10, 11, 12, 14, 15)
TASKS = tuple(f"control-pulses-{i:02d}" for i in PULSES) + tuple(
    f"readout-{i:02d}" for i in READOUT
)
CASE_COUNT = 8
HIDDEN_COUNT = 8192
ANGLE_SCALE = np.array([1, 2 / np.pi, 2 / np.pi])
FIDELITY = 0.993
OPTIONS = ("hold", "a", "b", "c", "d")
PULSE_AXES = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, -1), (0, 1, 1), (1, -1, 1))
PULSE_KINDS = (
    "rotation angle",
    "drive phase",
    "detuning",
    "angle and phase",
    "angle and detuning",
    "phase and detuning",
    "three-axis drive",
)
READOUT_KINDS = (
    "rotation",
    "offset",
    "unequal noise",
    "correlated noise",
    "rotation and offset",
    "offset and covariance",
    "rotated covariance",
    "channel inversion",
    "phase and gain",
    "asymmetric noise",
    "mixed readout drift",
)
PULSE_PROMPT = (
    "Choose one pulse correction per operating window. The measured drive residuals are in "
    "radians for X, Y and Z. Each listed correction adds its three numbers to the residual. "
    "The ideal drive is [pi, 0, 0]. The grader simulates new drive samples and counts the "
    "fraction of gates with average fidelity at least 0.993 to an ideal X gate. The rehearsal "
    "counts come from a smaller calibration sample than the residual summary. After adding "
    "the ideal drive, a vector (x,y,z) of length r has fidelity "
    "(4*(x/r)^2*sin(r/2)^2+2)/6. The rehearsal column shows passes out of separately sampled "
    "rehearsal gates for every correction, using the same samples across choices."
)
READOUT_PROMPT = (
    "Choose one readout rule per operating window. Each rule gives an I weight, a Q weight "
    "and a threshold. It predicts 1 where weight_I*I+weight_Q*Q is at least the threshold, "
    "and 0 otherwise. The calibration means are listed in preparation order 0 then 1. "
    "The common covariance is estimated from labeled calibration samples. Rehearsal counts "
    "come from a smaller labeled sample than the reported means and covariance. "
    "They list the number of correct predictions for each label. The grader averages the "
    "correct fractions for labels 0 and 1 on independent readouts."
)


def substream(seed, task, case, purpose):
    token = f"{seed}/{task}/{case}/{purpose}".encode()
    return np.random.default_rng(int.from_bytes(hashlib.sha256(token).digest()[:16], "big"))


def order(rng, proposals):
    return {key: proposals[i] for key, i in zip(OPTIONS[1:], rng.permutation(4), strict=True)}


def gate_fidelity(residuals):
    drive = residuals + np.array([np.pi, 0, 0])
    radius = np.linalg.norm(drive, axis=-1)
    # sin(r/2)/r = sinc(r/(2*pi))/2, including the value at zero.
    overlap = drive[..., 0] * np.sinc(radius / (2 * np.pi))
    return (overlap**2 + 2) / 6


def pulse_case(seed, task, number, index):
    design = substream(seed, task, number, "device")
    rehearsal = substream(seed, task, number, "calibration")
    evaluation = substream(seed, task, number, "hidden")
    changed = number % 4 != 0
    axis = np.array(PULSE_AXES[index], dtype=float)
    axis /= np.linalg.norm(axis)
    center = design.choice((-1, 1)) * design.uniform(0.32, 0.48) * axis * changed
    matrix = np.eye(3) * design.uniform(0.100, 0.104, size=3)
    matrix[1, 0] = 0.003 * (index % 4 - 1)
    matrix[2, 1] = 0.002 * (index % 3 - 1)
    direction = design.normal(size=3)
    direction /= np.linalg.norm(direction)
    offset = design.uniform(0.045, 0.078) * direction
    scouting_center = center + matrix @ design.normal(size=3) / np.sqrt(7)
    options = {
        "hold": [0.0, 0.0, 0.0],
        **order(
            design,
            [
                np.round(plan / ANGLE_SCALE, 5).tolist()
                for plan in (
                    -scouting_center + offset,
                    -scouting_center - offset,
                    -0.55 * scouting_center - offset,
                    -1.42 * scouting_center + offset,
                )
            ],
        ),
    }
    count = 32 + 4 * (index % 3)
    preview_count = 12
    calibration = (rehearsal.normal(size=(count, 3)) @ matrix.T + center) / ANGLE_SCALE
    preview = (rehearsal.normal(size=(preview_count, 3)) @ matrix.T + center) / ANGLE_SCALE
    hidden = (evaluation.normal(size=(HIDDEN_COUNT, 3)) @ matrix.T + center) / ANGLE_SCALE
    calibrate = {
        key: int(np.sum(gate_fidelity(preview + plan) >= FIDELITY)) for key, plan in options.items()
    }
    test = {
        key: int(np.sum(gate_fidelity(hidden + plan) >= FIDELITY)) for key, plan in options.items()
    }
    mean = np.round(calibration.mean(axis=0), 4)
    known = max(options, key=lambda key: float(gate_fidelity(mean + options[key])))
    return (
        {
            "drive_residual_mean": mean.tolist(),
            "calibration_gates": count,
            "rehearsal_gates": preview_count,
            "options": {
                key: {"correction": plan, "rehearsal_passes": calibrate[key]}
                for key, plan in options.items()
            },
        },
        {"changed": changed, "successes": test, "trials": HIDDEN_COUNT, "known_method": known},
    )


def readout_counts(shot_sets, rule):
    normal, threshold = rule[:2], rule[2]
    return [
        int(np.count_nonzero((shots @ normal >= threshold) == label))
        for label, shots in enumerate(shot_sets)
    ]


def readout_case(seed, task, number, index):
    design = substream(seed, task, number, "device")
    rehearsal = substream(seed, task, number, "calibration")
    evaluation = substream(seed, task, number, "hidden")
    changed = number % 8 != 0
    angle = design.choice((-1, 1)) * design.uniform(0.45, 1.05) + 0.20 * index if changed else 0
    axis = np.array([np.cos(angle), np.sin(angle)])
    tilt = np.array([-axis[1], axis[0]])
    orientation = np.array([axis, tilt]).T
    shape = np.array(
        [[design.uniform(0.76, 1.18), 0.0], [0.11 * (index % 5 - 2), design.uniform(0.73, 1.33)]]
    )
    transform = orientation @ shape
    covariance = transform @ transform.T
    level = design.uniform(0.70, 0.735)
    half_difference = level * (transform @ np.array([1.0, 0.0]))
    center = (
        (
            design.choice((-1, 1)) * design.uniform(2.2, 2.8) * np.array([1.0, 0.3])
            + design.uniform(-0.45, 0.45) * tilt
        )
        if changed
        else np.zeros(2)
    )
    means = np.array([center - half_difference, center + half_difference])
    normal = np.linalg.solve(covariance, half_difference)
    normal /= np.linalg.norm(normal)
    cross = np.array([-normal[1], normal[0]])
    rough_center = center + 0.21 * (transform @ design.normal(size=2))
    rough_normal = normal + 0.23 * design.normal() * cross

    def rule(direction, shift=0.0):
        return np.round([*direction, direction @ rough_center + shift], 5).tolist()

    skew = design.uniform(0.30, 0.65)
    displacement = design.uniform(0.25, 0.55)
    options = {
        "hold": [1.0, 0.0, 0.0],
        **order(
            design,
            (
                rule(rough_normal + skew * cross, displacement),
                rule(rough_normal - skew * cross, -displacement),
                rule(rough_normal, -displacement),
                rule(rough_normal, displacement),
            ),
        ),
    }

    def samples(rng, n):
        return [rng.normal(size=(n, 2)) @ transform.T + mean for mean in means]

    count = 36 + 8 * (index % 4)
    preview_count = 18
    calibration = samples(rehearsal, count)
    preview = samples(rehearsal, preview_count)
    hidden = samples(evaluation, HIDDEN_COUNT)
    calibrate = {key: readout_counts(preview, plan) for key, plan in options.items()}
    test = {key: sum(readout_counts(hidden, plan)) for key, plan in options.items()}
    means_hat = np.round(np.array([rows.mean(axis=0) for rows in calibration]), 4)
    covariance_hat = np.round(sum(np.cov(rows, rowvar=False) for rows in calibration) / 2, 4)

    def estimated_accuracy(key):
        weights, threshold = np.array(options[key][:2]), options[key][2]
        spread = np.sqrt(2 * (weights @ covariance_hat @ weights))
        lower, upper = (means_hat @ weights - threshold) / spread
        return 0.5 + 0.25 * (math.erf(upper) - math.erf(lower))

    known = max(options, key=estimated_accuracy)
    return (
        {
            "calibration_means": np.round(means_hat, 4).tolist(),
            "calibration_covariance": np.round(covariance_hat, 4).tolist(),
            "calibration_shots_per_label": count,
            "rehearsal_shots_per_label": preview_count,
            "options": {
                key: {"rule": plan, "rehearsal_correct": calibrate[key]}
                for key, plan in options.items()
            },
        },
        {"changed": changed, "successes": test, "trials": 2 * HIDDEN_COUNT, "known_method": known},
    )


def generate(task, seed):
    if task not in TASKS:
        raise ValueError("Unknown operating-window task")
    kind, number = task.rsplit("-", 1)
    pulse = kind == "control-pulses"
    index = (PULSES if pulse else READOUT).index(int(number))
    simulator = pulse_case if pulse else readout_case
    cases, answers = {}, {}
    for number in range(CASE_COUNT):
        key = f"W{number + 1:02d}"
        cases[key], answers[key] = simulator(seed, task, number, index)
    observations = {
        "device_condition": (PULSE_KINDS if pulse else READOUT_KINDS)[index],
        "windows": cases,
    }
    prompt = PULSE_PROMPT if pulse else READOUT_PROMPT
    return prompt, observations, answers


def reference_scores(answers):
    return {
        "best_per_window": float(
            np.mean([max(row["successes"].values()) / row["trials"] for row in answers.values()])
        ),
        "known_method": float(
            np.mean(
                [row["successes"][row["known_method"]] / row["trials"] for row in answers.values()]
            )
        ),
        "nominal": float(
            np.mean([row["successes"]["hold"] / row["trials"] for row in answers.values()])
        ),
        "minimum_drift_gain": min(
            (row["successes"][row["known_method"]] - row["successes"]["hold"])
            / (row["trials"] - row["successes"]["hold"])
            for row in answers.values()
            if row["changed"]
        ),
    }
