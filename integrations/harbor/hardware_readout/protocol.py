"""Shared acquisition contract for the hardware-readout task."""

import json
import math
import os
from collections import Counter
from pathlib import Path
from tempfile import NamedTemporaryFile

from verify import PATTERNS

PUBS = (("calibration", "0"), ("evaluation", "1"), ("calibration", "1"), ("evaluation", "0"))
REGISTERS = ("first", "second", "third")
SHOTS = 1024
TIME_KEYS = ("created", "running", "finished")
USAGE_KEYS = ("quantum_seconds", "qpu_charge_time_seconds", "value")


def write_json(path, data):
    with NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            json.dump(data, stream, indent=2, allow_nan=False)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
            os.link(temp, path)
        finally:
            temp.unlink(missing_ok=True)


def has_execution_evidence(timestamps, usage):
    return all(timestamps.get(key) for key in TIME_KEYS) and any(
        type(value := usage.get(key)) in (int, float) and math.isfinite(value) and value > 0
        for key in USAGE_KEYS
    )


def pattern_counts(patterns):
    counts = Counter(patterns)
    if set(counts) - set(PATTERNS) or sum(counts.values()) != SHOTS:
        raise ValueError("Unexpected joint readout data")
    return {key: counts[key] for key in PATTERNS}
