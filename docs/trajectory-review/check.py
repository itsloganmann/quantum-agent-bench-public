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
HEADROOM = MATRIX.with_name("qec-headroom-by-condition-c5b0cf3.csv")
PINS = {
    "headroom": "ae7dbabc75baa9139209d6649515ff5904dbbd435f6053898dfbd9ebeca656fa",
    "matrix": "92ff13a1ab0031beb472c9d17522b22802f93977f045cb595b70df101d7de161",
    "attempts.csv": "6bc75dd6eb918d02f3fda277f55cd85a91669959ce622718e482ccf49ecba015",
    "checks.csv": "747af511c5759cf8b1ec90152689977f6fe321d066221d4dc0a542b64af7a422",
    "commitments.csv": "517ddaff6d75041a5c385942acd493a741740a0f2b100d48e4c9fb29ebf30230",
    "events.csv": "51db93accecbcc2b4f3aa1ad96f1358b2def15b71dd44c62b17da95b18a79a27",
    "readout-13.csv": "9e8fb1553af35cb94d6d227aa9b33f7fbc1c2eff13fa47c5790018c953da94a3",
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


def decoder_references():
    # This older table supplies task constants only. Its grade counts belong
    # to a different snapshot and must never enter the linked cohort.
    rows = read(HEADROOM, "headroom")
    refs = {
        row["task"]: (
            int(row["shots_per_grade"]),
            int(row["ordinary_errors"]),
            int(row["best_archived_non_oracle_errors"]),
        )
        for row in rows
    }
    require(len(rows) == len(refs) == 15, "Decoder reference coverage")
    return refs


def decoder_comparison(attempt, logical_errors, references):
    """Recount a linked grade. Never invert a floored score to guess errors."""
    k = attempt["id"]
    errors, shots = logical_errors
    expected, ordinary, stronger = references[attempt["task"]]
    require(
        shots == expected == 300000 and 0 < stronger < ordinary <= shots,
        k + " decoder reference",
    )
    score = max(Decimal(0), Decimal(ordinary - errors) / ordinary)
    require(abs(score - Decimal(attempt["score"])) <= Decimal("1e-8"), k + " decoder score")
    return errors, shots, ordinary, stronger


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
        len(linked) == 1621 and totals["active", "matched"] == 1537, "Trace coverage"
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
    for version, expected in (
        ("hardware-readout-weak-preparation-v3", 25),
        ("European call pricing v0", 17),
    ):
        graded = [a for a in attempts if a["version"] == version and a["state"] == "verified"]
        require(
            len(graded) == expected and all(a["id"] in linked for a in graded),
            version + " coverage",
        )
    # Each recovery has one recorded message per event, starting at line 3.
    pulse_recoveries = {
        "Q0080": (4, 1),
        "Q0394": (5, 2),
        "Q0704": (4, 1),
        "Q0706": (5, 1),
        "Q0756": (4, 1),
    }
    require(
        {s["id"] for s in checks if s["check"] == "reported_fix_gap"}
        == set(pulse_recoveries),
        "Pulse recovery coverage",
    )
    require(
        set(pulse_recoveries)
        <= {c["id"] for c in commitments if c["separate_grade_sha256"]},
        "Pulse review digest",
    )
    require(
        {a["id"] for a in attempts if a["link"] == "unscored"}
        >= {"Q0082", "Q0446"},
        "Unscored pulse recoveries",
    )
    references = decoder_references()
    decoder = Counter()
    outcomes = Counter()
    comparisons = {}
    evidence = {}
    for k, a in linked.items():
        seq = steps[k]
        lines = [int(s["line"]) for s in seq]
        require(lines == sorted(set(lines)) and min(lines) > 0, k + " event order")
        require(
            all(
                s["kind"] in {"command", "edit", "message", "mcp"}
                and s["status"] in {"completed", "failed"}
                and (
                    s["kind"] != "mcp"
                    or (
                        s["activity"] == "other"
                        and not s["leading_program"]
                        and not s["lines"]
                    )
                )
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
        if k in pulse_recoveries:
            messages, submitted = pulse_recoveries[k]
            require(
                a["turns"] == "1"
                and a["other_items"] == "0"
                and lines == list(range(3, 3 + messages))
                and all(
                    s["kind"] == "message"
                    and s["status"] == "completed"
                    and not (s["activity"] or s["leading_program"] or s["lines"])
                    for s in seq
                )
                and counts == {"reported_fix_gap": (submitted, submitted)},
                k + " archived pulse review",
            )
        if a["version"] == "hardware-readout-weak-preparation-v3":
            require(
                set(counts) == {"above_empirical_minimum"}
                and counts["above_empirical_minimum"][1] == 16,
                k + " preparation patterns",
            )
        if a["version"] == "European call pricing v0":
            require(
                set(counts) == {"circuit_exception"}
                and counts["circuit_exception"][1] == 8,
                k + " pricing cases",
            )
            if counts["circuit_exception"][0] == 8:
                require(Decimal(a["score"]) == 0, k + " full exception score")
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
        if a["task"].startswith("Error correction "):
            flags = {
                "reported",
                "adequate_correct",
                "diagnosis_correct",
                "passed_absolute",
                "passed_relative",
            }
            require(
                set(counts) == flags | {"logical_errors"}
                and all(counts[c][1] == 1 for c in flags),
                k + " decoder",
            )
            comparisons[k] = decoder_comparison(a, counts["logical_errors"], references)
            errors, _, _, stronger = comparisons[k]
            passed = all(counts[c][0] for c in flags)
            decoder[any(s["status"] == "failed" for s in tools), passed] += 1
            difference = errors - stronger
            outcomes[passed, (difference > 0) - (difference < 0)] += 1
    require(
        decoder
        == {
            (True, True): 162,
            (True, False): 75,
            (False, True): 21,
            (False, False): 12,
        },
        "Decoder tools and scientific checks",
    )
    require(
        sum(
            a["task"].startswith("Error correction ") and a["link"] == "unlinked"
            for a in attempts
        )
        == 48,
        "Decoder gaps",
    )
    ids = {k for k, a in linked.items() if a["task"] == "Readout 13"}
    require(
        ids == {r["id"] for r in readout} and len(ids) == len(readout) == 26,
        "Readout cohort",
    )
    pairs = Counter()
    # The same stable case and starting classifier are used for every setting.
    outcomes_by_alarm = {0: Counter(), 1: Counter()}
    higher_after_alarm = set()
    alarms = misses = 0
    for r in readout:
        k = r["id"]
        alarm, miss = int(r["false_alarm"]), int(r["missed_shift"])
        before, after = Decimal(r["installed_error"]), Decimal(r["submitted_error"])
        require(
            before.is_finite()
            and before == Decimal("0.041500")
            and after.is_finite()
            and 0 <= after <= 1
            and alarm in (0, 1) and miss in (0, 1),
            k + " readout values",
        )
        require(
            evidence[k]["change_check_failed"] == (alarm + miss, 2),
            k + " change checks",
        )
        # Swapping two rows can preserve all totals and invalidate a worked example.
        if k == "Q2186":
            require(
                (alarm, miss) == (1, 1) and after - before == Decimal("-0.000375"),
                k + " worked example",
            )
        if k == "Q2229":
            require((alarm, miss) == (0, 1), k + " worked example")
        direction = "lower" if after < before else "higher" if after > before else "tied"
        outcomes_by_alarm[alarm][direction] += 1
        if alarm and direction == "higher":
            higher_after_alarm.add(k)
        pairs[alarm, miss] += 1
        alarms += alarm
        misses += miss
    lower = outcomes_by_alarm[1]["lower"]
    require(
        higher_after_alarm == {"Q2206"},
        "Expected a strict increase only for Q2206 among false alarms",
    )
    require(
        pairs == {(0, 0): 6, (0, 1): 2, (1, 0): 15, (1, 1): 3} and lower == 17,
        "Readout decision pairs",
    )
    require(
        sum("below_best_windows" in row for row in evidence.values()) == 864,
        "Window count",
    )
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
        f"Readout 13 pairs by (false_alarm, missed_shift): {dict(sorted(pairs.items()))}. "
        f"Both correct: {pairs[0, 0]}/{len(ids)}."
    )
    for flag, label in ((1, "False alarm"), (0, "No false alarm")):
        counts = outcomes_by_alarm[flag]
        print(
            f"{label} on the stable case ({sum(counts.values())} attempts). "
            f"Assignment error relative to the installed rule "
            f"({counts['lower']} lower, {counts['tied']} tied, {counts['higher']} higher)."
        )
    for failed in (True, False):
        n = decoder[failed, True]
        total = n + decoder[failed, False]
        label = "with" if failed else "without"
        print(
            f"Decoder attempts {label} a recorded tool failure: {n}/{total} passed all five checks."
        )
    print("Linked decoder attempts by errors relative to the stronger archived reference")
    for passed in (True, False):
        label = "passed all five checks" if passed else "missed at least one check"
        fewer, equal, more = (outcomes[passed, sign] for sign in (-1, 0, 1))
        print(f"{fewer + equal + more} {label} ({fewer} fewer, {equal} equal, {more} more)")
    print(
        "Verified public consistency only. Raw submissions, event content and private grades were not replayed."
    )
    return comparisons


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
    comparisons = verify(read(args.matrix), *tables.values())
    if args.id:
        require(args.id in {v["id"] for v in tables["attempts"]}, "Unknown cell ID")
        if args.id in comparisons:
            errors, shots, ordinary, stronger = comparisons[args.id]
            print(f"\n{args.id} had {errors} errors in {shots} shots")
            print(f"Savings against ordinary matching ({ordinary}) = {ordinary - errors:+d}")
            print(f"Savings against the stronger reference ({stronger}) = {stronger - errors:+d}")
        for name, rows in tables.items():
            subset = [r for r in rows if r["id"] == args.id]
            if subset:
                print("\n" + name)
                print(" | ".join(subset[0].keys()))
                for row in subset:
                    print(" | ".join(row.values()))
                    if name == "readout-13":
                        delta = Decimal(row["submitted_error"]) - Decimal(row["installed_error"])
                        print(
                            f"{args.id} stable assignment error changed by "
                            f"{100 * delta:+.4f} percentage points."
                        )


if __name__ == "__main__":
    main()
