"""Use within-class frequencies to give both detector labels equal weight."""

import json
from pathlib import Path

cases = json.loads(Path("/app/observations.json").read_bytes())["cases"]
answer = {}
for uid, w in cases.items():
    zero, one = w["0"], w["1"]
    n0, n1 = sum(zero.values()), sum(one.values())
    for pattern in zero:
        answer[uid + pattern] = "1" if one[pattern] * n0 > zero[pattern] * n1 else "0"
Path("/app/submission.json").write_text(json.dumps(answer))
