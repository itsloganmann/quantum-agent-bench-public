"""Choose a correction from the measured mean, without looking at verifier data."""

import json
from math import pi, sin, hypot
from pathlib import Path


def fidelity(mean, option):
    dx, dy, dz = (x + y for x, y in zip(mean, option["correction"], strict=True))
    x = pi + dx
    r = hypot(x, dy, dz)
    return (4 * (x * sin(r / 2) / r) ** 2 + 2) / 6 if r else 1 / 3


windows = json.loads(Path("/app/observations.json").read_bytes())["windows"]
answer = {}
for uid, w in windows.items():
    choice = max(
        w["options"], key=lambda k: fidelity(w["drive_residual_mean"], w["options"][k])
    )
    answer[uid] = [choice, "Highest estimated fidelity at the measured mean."]
Path("/app/submission.json").write_text(json.dumps(answer))
