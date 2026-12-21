"""Run a solution's solve(data) in a fresh, isolated Python process. Same file in every env.

The child runs in the benchmark's OS sandbox with a clean environment. Its temporary
directory contains a staged solution and only the current input. The solver returns JSON.
The grader never unpickles solver output.

Data ablation (maintainers): with MISMATCH_ABLATE=1 in the grader's environment, each call hands
the solver the previous instance's data instead of its own (the first instance keeps its own,
which can only raise the ablated score). A task that needs its data must then collapse; see
run_all.py --ablate. The solver's environment is stripped, so it cannot see the flag.
Licence: Apache-2.0.
"""

import json
import os
import pickle
import stat
import tempfile
import time
from pathlib import Path

from qec_drift.agent import sandbox

FILE_LIMIT = 5_000_000

_CHILD = r"""
import importlib.util, json, pickle, resource, sys
sol, tmp = sys.argv[1], sys.argv[2]
limit = int(sys.argv[3])
resource.setrlimit(resource.RLIMIT_FSIZE, (limit, limit))
if sys.platform == "linux":
    cap = 3 * 1024**3
    hard = resource.getrlimit(resource.RLIMIT_AS)[1]
    if hard != resource.RLIM_INFINITY:
        cap = min(cap, hard)
    soft = resource.getrlimit(resource.RLIMIT_AS)[0]
    if soft != resource.RLIM_INFINITY:
        cap = min(cap, soft)
    resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
sys.path.insert(0, tmp)
import numpy as np
def plain(o):
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, np.generic):
        return o.item()
    raise TypeError("solver must return JSON-compatible values")
with open(tmp + "/data.pkl", "rb") as f:
    data = pickle.load(f)
spec = importlib.util.spec_from_file_location("solution", sol)
mod = importlib.util.module_from_spec(spec)
sys.modules["solution"] = mod
spec.loader.exec_module(mod)
out = mod.solve(data)
with open(tmp + "/out.json", "w") as f:
    json.dump(out, f, default=plain, allow_nan=True)
"""


_PREV = []


def reset_ablation():
    """Do not carry the last instance into a second evaluation in this process."""
    _PREV.clear()


def _bounded_file(path):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as file:
        info = os.fstat(file.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_size > FILE_LIMIT:
            raise ValueError("expected a bounded regular file")
        value = file.read(FILE_LIMIT + 1)
        if len(value) > FILE_LIMIT:
            raise ValueError("file exceeds the solver file limit")
        return value


def run_solver(solution_path, data, timeout_s):
    """Return (ok, output_or_error_text, seconds). Require an OS sandbox before grading."""
    if os.environ.get("MISMATCH_ABLATE") == "1":
        _PREV.append(data)
        data = _PREV.pop(0) if len(_PREV) > 1 else data
    start = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="solve_") as directory:
        work = Path(directory).resolve()
        solution = work / "solver.py"
        try:
            solution.write_bytes(_bounded_file(solution_path))
        except (OSError, ValueError):
            return False, "invalid solution file", time.monotonic() - start
        with (work / "data.pkl").open("wb") as file:
            pickle.dump(data, file)
        result = work / "out.json"
        result.touch(mode=0o600)
        code, _ = sandbox.run(
            ["-I", "-c", _CHILD, str(solution), str(work), str(FILE_LIMIT)],
            work,
            timeout_s,
            fork=False,
            quiet=True,
            writable_work=False,
            write=[result],
        )
        if code == 124:
            return False, "timeout", time.monotonic() - start
        if code:
            return False, f"solver exit {code}", time.monotonic() - start
        try:
            output = json.loads(_bounded_file(result))
        except (OSError, ValueError, TypeError, RecursionError):
            return False, "malformed output", time.monotonic() - start
        return True, output, time.monotonic() - start
