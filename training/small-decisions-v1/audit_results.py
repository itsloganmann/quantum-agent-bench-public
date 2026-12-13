"""Check the published training receipts and three post hoc shortcut rules offline."""
from collections import Counter
import hashlib
import json

from pathlib import Path

HERE = Path(__file__).resolve().parent
LABELS = "ABC"
RUN_SHA256 = "3e911f86316546ce8623aea9ffb4aef342d9c71102d5a7592f397e4950d8c055"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def checked_run():
    raw = (HERE / "results" / "run.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == RUN_SHA256, "run record mismatch")
    run = json.loads(raw)
    for name, expected in run["source_files_sha256"].items():
        actual = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        require(actual == expected, f"source mismatch for {name}")
    return run


def shortcut(family, facts):
    if family == "readout":
        indices = [i for i, (fp, fn) in enumerate(facts["counts"]) if fp < 10 and fn < 10]
        require(len(indices) == 1, "expected one threshold with single-digit counts")
        return LABELS[indices[0]]
    if family == "pulse":
        ticks = facts["ticks"]
        latest = max(t for t in ticks if t <= facts["limit"])
        return LABELS[ticks.index(latest)]
    if family == "decoder":
        noisy = facts["noisy"]
        return "A" if noisy <= 2 else "C" if noisy >= 8 else "B"
    raise ValueError("unexpected family")


def main():
    # Check the pinned record and every source digest before importing the grader.
    run = checked_run()
    from verify import compare, data, load_predictions

    rows = data()
    path = HERE / "results"
    require(hashlib.sha256((HERE / "train.jsonl").read_bytes()).hexdigest() == run["config"]["data"],
            "training manifest mismatch")
    predictions = []
    for tag in ("before", "after"):
        file = path / (tag + ".jsonl")
        require(hashlib.sha256(file.read_bytes()).hexdigest() == run[tag]["predictions_sha256"],
                f"{tag} file differs from run record")
        predictions.append(load_predictions(file, rows))
    raw = (path / "scores.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == run["scoring_sha256"], "score file mismatch")
    scores = json.loads(raw)
    scores.pop("training_pair_resampling")
    require(compare(rows, *predictions) == scores, "training counts differ")
    print("Training counts match the saved predictions.")
    matched = Counter()
    for row in rows:
        action = shortcut(row["family"], row["facts"])
        require(action == row["answer"], f"shortcut mismatch on {row['id']}")
        matched[row["family"]] += 1
    require(matched == {"decoder": 96, "pulse": 96, "readout": 96}, "incomplete coverage")
    for family, count in sorted(matched.items()):
        print(f"{family} shortcut matched {count}/96 labels.")


if __name__ == "__main__":
    main()
