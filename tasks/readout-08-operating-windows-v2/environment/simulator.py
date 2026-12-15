"""Generate practice observations and separate reference outcomes."""

import hashlib
import math

import numpy as np

READOUT = (1, 2, 4, 5, 6, 8, 10, 11, 12, 14, 15)

CASE_COUNT = 8

HIDDEN_COUNT = 8192

OPTIONS = ("hold", "a", "b", "c", "d")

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


def substream(seed, task, case, purpose):
    token = f"{seed}/{task}/{case}/{purpose}".encode()
    return np.random.default_rng(int.from_bytes(hashlib.sha256(token).digest()[:16], "big"))


def order(rng, proposals):
    return {key: proposals[i] for key, i in zip(OPTIONS[1:], rng.permutation(4), strict=True)}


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
    if task != "readout-08":
        raise ValueError("Wrong task for this package")
    index = READOUT.index(int(task.rsplit("-", 1)[1]))
    windows, outcomes = {}, {}
    for number in range(CASE_COUNT):
        key = f"W{number + 1:02d}"
        windows[key], outcomes[key] = readout_case(seed, task, number, index)
    observations = {"device_condition": READOUT_KINDS[index], "windows": windows}
    return observations, outcomes
