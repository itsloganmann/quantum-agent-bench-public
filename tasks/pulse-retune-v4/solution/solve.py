"""Choose the adjustment nearest the negative mean residual."""

import json
from math import dist
from statistics import fmean
from pathlib import Path

cases = json.loads(Path("/app/observations.json").read_bytes())["cases"]
answer = {}
for uid, w in cases.items():
    target = [-fmean(axis) for axis in zip(*w["signed_noise_samples"], strict=True)]
    answer[uid] = min(w["adjustments"], key=lambda k: dist(w["adjustments"][k], target))
Path("/app/submission.json").write_text(json.dumps(answer))
