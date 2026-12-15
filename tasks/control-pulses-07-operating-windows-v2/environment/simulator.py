"""Generate practice observations and separate reference outcomes."""

import hashlib

import numpy as np

PULSES = (4, 5, 7, 10, 11, 12, 13)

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


def generate(task, seed):
    if task != "control-pulses-07":
        raise ValueError("Wrong task for this package")
    index = PULSES.index(int(task.rsplit("-", 1)[1]))
    windows, outcomes = {}, {}
    for number in range(CASE_COUNT):
        key = f"W{number + 1:02d}"
        windows[key], outcomes[key] = pulse_case(seed, task, number, index)
    observations = {"device_condition": PULSE_KINDS[index], "windows": windows}
    return observations, outcomes
