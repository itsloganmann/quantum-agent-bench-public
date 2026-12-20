"""Recount the public projection offline. No model, credentials, network, or private log needed."""

import argparse
import csv
import hashlib
import io
import re
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MATRIX = ROOT.parents[1] / "data/audits/codex-52-task-effort-scores.csv"
RETIRED = {"pulse-budget-v4", "readout-window-v3", "pqc-migration-v5"}
PINS = {
    "matrix": "92ff13a1ab0031beb472c9d17522b22802f93977f045cb595b70df101d7de161",
    "attempts.csv": "b40290befe18f1671d26bcaddea43eb63d7c0266bb026df3d3119abf4cca8bc3",
    "checks.csv": "aadc89669ee5f77b09a744adc64bef0ec9674534191f040f29a3d695f403c7d5",
    "commitments.csv": "d3ae174756593f1c29ad793a1207ff9c67b3d56a4fcc7bca920e9b38392a4cbb",
    "events.csv": "3bf23448e4c62c33a8088c5d6ea6fb5f9a05d3597d292a2adf604aabfe68a299",
    "readout-13.csv": "b6bfa57c54f4a2709401801a52913101abc8157196d0f2c2e7c3cbe7345aeae3",
}


def require(test, reason):
    if not test:
        raise ValueError(reason)


def read(path, key="matrix"):
    data = path.read_bytes()
    require(
        hashlib.sha256(data).hexdigest() == PINS[key],
        f"Unexpected file version: {path.name}",
    )
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def grouped(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[r["id"]].append(r)
    return groups


def verify(matrix, attempts, events, checks, readout, commitments):
    require(len(matrix) == len(attempts) == 2704, "Matrix length")
    linked = {}
    totals = Counter()
    for i, (m, a) in enumerate(zip(matrix, attempts), 1):
        k = f"Q{i:04}"
        require(
            a["id"] == k
            and (
                a["task"],
                a["version"],
                a["model"],
                a["effort"],
                a["score"],
                a["state"],
            )
            == (
                m["task"],
                m["task_version"],
                m["model"],
                m["reasoning_effort"],
                m["score_0_to_1"],
                m["state"],
            ),
            k + " matrix mismatch",
        )
        series = "retired" if a["version"] in RETIRED else "active"
        require(a["series"] == series, k + " series")
        totals[series, a["link"]] += 1
        if a["state"] == "verified":
            require(
                a["link"] in ("matched", "unlinked") and a["score"] != "",
                k + " missing score",
            )
        else:
            require(a["link"] == a["state"] and not a["score"], k + " unexpected score")
        if a["link"] == "matched":
            linked[k] = a
        else:
            require(
                not any(
                    a[c]
                    for c in [
                        "turns",
                        "messages",
                        "tools",
                        "failed_tools",
                        "other_items",
                    ]
                ),
                k + " unsupported counts",
            )
    require(
        len(linked) == 1428 and totals["active", "matched"] == 1350, "Trace coverage"
    )
    steps = grouped(events)
    signals = grouped(checks)
    require(
        set(steps) == set(signals) == set(linked) == {r["id"] for r in commitments},
        "Coverage mismatch",
    )
    require(
        len(commitments)
        == len({r["event_stream_sha256"] for r in commitments})
        == len(linked),
        "Repeated source",
    )
    for r in commitments:
        for col in ("event_stream_sha256", "receipt_sha256", "separate_grade_sha256"):
            if col == "separate_grade_sha256" and not r[col]:
                continue
            require(re.fullmatch("[0-9a-f]{64}", r[col]), r["id"] + " invalid digest")
    evidence = {}
    for k, a in linked.items():
        seq = steps[k]
        lines = [int(s["line"]) for s in seq]
        require(lines == sorted(set(lines)) and min(lines) > 0, k + " event order")
        require(
            all(
                s["kind"] in {"command", "edit", "message"}
                and s["status"] in {"completed", "failed"}
                for s in seq
            ),
            k + " event type",
        )
        tools = [s for s in seq if s["kind"] != "message"]
        require(
            (
                len(tools),
                len(seq) - len(tools),
                sum(s["status"] == "failed" for s in tools),
            )
            == tuple(int(a[c]) for c in ["tools", "messages", "failed_tools"]),
            k + " event counts",
        )
        counts = {s["check"]: (int(s["count"]), int(s["total"])) for s in signals[k]}
        require(
            len(counts) == len(signals[k])
            and all(0 <= n <= d and d > 0 for n, d in counts.values()),
            k + " invalid check",
        )
        evidence[k] = counts
        if a["version"] == "operating-windows-v2":
            n, d = counts["correct"]
            best, m = counts["best_in_menu"]
            lost, windows = counts["below_best_windows"]
            require(
                m == d and best >= n and windows == 8 and ((lost > 0) == (best > n)),
                k + " menu",
            )
            require(
                abs(Decimal(n) / d - Decimal(a["score"])) <= Decimal("1e-8"),
                k + " window score",
            )
        if "logical_errors" in counts:
            require(
                counts["logical_errors"][1] == 300000
                and all(
                    counts[c][1] == 1
                    for c in (
                        "reported",
                        "adequate_correct",
                        "passed_absolute",
                        "passed_relative",
                    )
                ),
                k + " decoder",
            )
    ids = {k for k, a in linked.items() if a["task"] == "Readout 13"}
    require(
        ids == {r["id"] for r in readout} and len(ids) == len(readout) == 18,
        "Readout cohort",
    )
    alarms = lower = misses = 0
    for r in readout:
        k = r["id"]
        alarm, miss = int(r["false_alarm"]), int(r["missed_shift"])
        before, after = Decimal(r["installed_error"]), Decimal(r["submitted_error"])
        require(
            0 <= before <= 1 and 0 <= after <= 1 and alarm in (0, 1) and miss in (0, 1),
            k + " readout values",
        )
        require(
            evidence[k]["change_check_failed"] == (alarm + miss, 2),
            k + " change checks",
        )
        alarms += alarm
        lower += int(alarm and after < before)
        misses += miss
    print("Series     Linked   Unlinked   Unscored   No grade")
    for label in ["active", "retired"]:
        print(
            f"{label:8}",
            *(
                f"{totals[label, col]:9}"
                for col in ("matched", "unlinked", "unscored", "no_grade")
            ),
        )
    print(
        f"{len(events):,} events, {len(checks):,} check rows. Readout 13: {alarms}/{len(ids)} false alarms, {lower} of those lowered error. {misses} misses on the other case."
    )
    print(
        "Verified public consistency only. Raw submissions, event content and private grades were not replayed."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", nargs="?", help="Print one cell, e.g. Q1356")
    parser.add_argument(
        "--matrix",
        type=Path,
        default=MATRIX,
        help="Original score matrix from commit 33148b4",
    )
    args = parser.parse_args()
    tables = {
        name: read(ROOT / (name + ".csv"), name + ".csv")
        for name in ("attempts", "events", "checks", "readout-13", "commitments")
    }
    verify(read(args.matrix), *tables.values())
    if args.id:
        require(args.id in {v["id"] for v in tables["attempts"]}, "Unknown cell ID")
        for name, rows in tables.items():
            subset = [r for r in rows if r["id"] == args.id]
            if subset:
                print("\n" + name)
                print(" | ".join(subset[0].keys()))
                for row in subset:
                    print(" | ".join(row.values()))


if __name__ == "__main__":
    main()
