"""Descriptive sensitivity to the mix of training pairs, never a transfer test."""
from collections import defaultdict
import json
import random
import sys

from verify import FAMILIES, compare, data, load_predictions
from pathlib import Path

SEED = 1298851
DRAWS = 50_000


def summary(rows, before, after):
    report = compare(rows, before, after)
    groups = {family: defaultdict(int) for family in FAMILIES}
    for item in rows:
        key, label = item["id"], item["answer"]
        groups[item["family"]][item["group"]] += (after[key] == label) - (before[key] == label)
    randomizer = random.Random(SEED)
    effects = [list(group.values()) for group in groups.values()]
    totals = sorted(sum(sum(randomizer.choices(values, k=len(values))) for values in effects)
                    for _ in range(DRAWS))
    # Inverse empirical CDF on the finite distribution of paired resamples.
    endpoints = [100.0 * totals[k - 1] / len(rows) for k in (DRAWS // 40, 39 * DRAWS // 40)]
    report["training_pair_resampling"] = {
        "draws": DRAWS, "seed": SEED, "central_95_pp": endpoints,
        "meaning": "Training-set composition sensitivity only. Both predictions are fixed."
    }
    return report


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 paired.py before.jsonl after.jsonl")
    bank = data()
    print(json.dumps(summary(bank, *(load_predictions(Path(p), bank) for p in sys.argv[1:])),
                     indent=2, sort_keys=True))
