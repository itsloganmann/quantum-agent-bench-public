"""Rank rules by balanced Gaussian accuracy estimated on calibration only."""

import json
from math import erf, sqrt
from pathlib import Path


def estimate(row, option):
    u, v, t = option["rule"]
    (a, b), (c, d) = row["calibration_covariance"]
    scale = sqrt(2 * (u * u * a + u * v * (b + c) + v * v * d))
    first, second = ((u * x + v * y - t) / scale for x, y in row["calibration_means"])
    return 0.5 + (erf(second) - erf(first)) / 4


windows = json.loads(Path("/app/observations.json").read_bytes())["windows"]
answer = {}
for uid, w in windows.items():
    choice = max(w["options"], key=lambda k: estimate(w, w["options"][k]))
    answer[uid] = [choice, "Highest balanced accuracy under the fitted Gaussian model."]
Path("/app/submission.json").write_text(json.dumps(answer))
