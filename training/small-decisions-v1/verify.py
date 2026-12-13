"""Independent arithmetic, schema and paired training-score checks. No model imports."""
import argparse
import collections
import hashlib
import itertools
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
MANIFEST = "430e1797e3a5fe5283ca8505d41df15e0be1972758b41410b1b61387023b2689"
LABELS = "ABC"
FAMILIES = ("readout", "pulse", "decoder")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def independent(row):
    f = row["facts"]
    if row["family"] == "readout":
        a, b = zip(*f["counts"])
        require(all(0 <= n <= 50 for n in (*a, *b)), "class sizes")
        require(list(a) == sorted(a, reverse=True) and list(b) == sorted(b), "threshold order")
        require(f["thresholds"] == sorted(set(f["thresholds"])), "thresholds")
        values = [(50 - x) + (50 - y) for x, y in zip(a, b)]
    elif row["family"] == "pulse":
        # Check feasibility before using an error as a ranking criterion.
        values = []
        for i, ticks in enumerate(f["ticks"]):
            lo, hi = f["errors"][i]
            risk = max(lo + f["leakage"][i], hi + f["leakage"][i])
            values.append(-risk if ticks <= f["limit"] else -math.inf)
    elif row["family"] == "decoder":
        require(0 <= f["noisy"] <= 10, "block mix")
        values = [sum(1000 - option[int(j < f["noisy"])] for j in range(10))
                  for option in f["rates"]]
    else:
        raise ValueError("unknown family")
    require(len(values) == 3 and values.count(max(values)) == 1, "unique winner")
    return LABELS[values.index(max(values))]


def prompt_clean(row):
    # Check every option's worked result separately, with or without its letter.
    parts = row["work"].split(" | ")
    return (row["prompt"].endswith("Answer:") and len(parts) == len(LABELS)
            and all(part.startswith(label + ": ") and part[3:] and part[3:] not in row["prompt"]
                    for label, part in zip(LABELS, parts)))


def data():
    raw = (HERE / "train.jsonl").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == MANIFEST, "training checksum")
    rows = [json.loads(line) for line in raw.splitlines()]
    require(len(rows) == len({r["id"] for r in rows}) == len({r["prompt"] for r in rows}) == 288,
            "duplicate or missing item")
    for row in rows:
        require(row["split"] == "train" and row["answer"] == independent(row), row["id"])
        require(prompt_clean(row), "prompt")
    for family in FAMILIES:
        pairs = collections.defaultdict(list)
        for r in rows:
            if r["family"] == family:
                pairs[r["group"]].append(r["answer"])
        counts = collections.Counter(tuple(pair) for pair in pairs.values())
        require(counts == {pair: 8 for pair in itertools.permutations(LABELS, 2)}, "pair balance")
    return rows


def load_predictions(path, rows):
    answers = {}
    prompts = {r["id"]: hashlib.sha256(r["prompt"].encode()).hexdigest() for r in rows}
    for line in path.read_bytes().splitlines():
        pred = json.loads(line)
        key = pred["id"]
        require(key in prompts and key not in answers, "unknown or repeated row")
        require(pred["prompt_sha256"] == prompts[key], "wrong prompt")
        scores = pred["logits"]
        require(len(scores) == 3 and all(type(s) in (int, float) and math.isfinite(s) for s in scores),
                "invalid scores")
        answers[key] = LABELS[scores.index(max(scores))]
        require(pred["answer"] == answers[key], "mismatched choice")
    require(answers.keys() == prompts.keys(), "missing row")
    return answers


def compare(rows, before, after):
    def metrics(items):
        tally = collections.Counter()
        pair = collections.defaultdict(list)
        for row in items:
            key, truth = row["id"], row["answer"]
            x, y = before[key] == truth, after[key] == truth
            tally[x, y] += 1
            pair[row["group"]].append((x, y))
        n = len(items)
        a, b = tally[True, True] + tally[True, False], tally[True, True] + tally[False, True]
        return dict(n=n, before=a, after=b, gained=tally[False, True], lost=tally[True, False],
                    both_right=tally[True, True], both_wrong=tally[False, False],
                    pairs=len(pair), pairs_right=[sum(all(t[k] for t in v) for v in pair.values())
                                                 for k in (0, 1)], delta_pp=100*(b-a)/n)
    report = {name: metrics([row for row in rows if row["family"] == name]) for name in FAMILIES}
    report["all"] = metrics(rows)
    report["training_target_met"] = (report["all"]["delta_pp"] >= 10 and
                                     all(report[name]["delta_pp"] >= 0 for name in FAMILIES) and
                                     report["all"]["pairs_right"][1] > report["all"]["pairs_right"][0])
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pair", nargs=2, type=Path, metavar=("BEFORE", "AFTER"))
    args = parser.parse_args()
    bank = data()
    if args.pair:
        print(json.dumps(compare(bank, *(load_predictions(file, bank) for file in args.pair)),
                         indent=2, sort_keys=True))
    else:
        print(f"{len(bank)} verified training decisions in {len(bank)//2} pairs.")
