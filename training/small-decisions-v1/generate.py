"""Rebuild the public training manifest using Python 3.12+ and no external data."""
import itertools
import json
import random
import sys

SEED = 5934187
LETTERS = "ABC"


def readout(rng, left, right):
    """Move the apparent class centers across three fixed decision thresholds."""
    offset = rng.randint(-15, 15)
    step = rng.randint(4, 9)
    thresholds = [offset + j * step for j in range(3)]
    # Each setting gives counts of false positives and false negatives out of
    # 50 commands per class. FP must fall and FN must rise with threshold.
    low = rng.randint(0, 3)
    high = rng.randint(0, 3)
    jump = rng.randint(9, 18)
    for target in (left, right):
        counts = [(low + 2 - j + jump * max(0, target - j),
                   high + j + jump * max(0, j - target)) for j in range(3)]
        options = [f"{t} mV: {a} false positives, {b} false negatives"
                   for t, (a, b) in zip(thresholds, counts)]
        question = ("Readout. Use the threshold with fewest mistakes across 50 zero "
                    "and 50 one commands. Add false positives and false negatives.")
        costs = [a + b for a, b in counts]
        work = [f"{a}+{b}={a+b}" for a, b in counts]
        yield question, options, costs, work, dict(thresholds=thresholds, counts=counts)


def pulse(rng, left, right):
    """Same pulses, different deadline. Lower robust error is better."""
    start = rng.randint(14, 36)
    durations = [start, start + rng.randint(3, 9), start + rng.randint(10, 16)]
    targets = [rng.randint(61, 80), rng.randint(37, 55), rng.randint(17, 32)]
    leakage = [rng.randint(1, 7) for _ in LETTERS]
    errors = []
    for total, leak in zip(targets, leakage):
        peak = total - leak
        pair = [peak, rng.randint(1, peak - 1)]
        rng.shuffle(pair)
        errors.append(pair)
    options = [f"{t} ticks: errors {a}, {b}, leakage {c}"
               for t, (a, b), c in zip(durations, errors, leakage)]
    for target in (left, right):
        limit = durations[target] + rng.randint(0, 1)
        # A difference of one tick is possible between the last two durations.
        if target < 2:
            limit = min(limit, durations[target + 1] - 1)
        question = (f"Pulse control. Deadline {limit} ticks inclusive. Exclude late pulses. "
                    "Minimize the larger of two detuning errors plus leakage. All errors in ppm.")
        costs = [total if t <= limit else None for total, t in zip(targets, durations)]
        work = [f"max({a},{b})+{c}={total}" if t <= limit else f"{t}>{limit}, late"
                for t, (a, b), c, total in zip(durations, errors, leakage, targets)]
        yield question, options, costs, work, dict(limit=limit, ticks=durations,
                                                  errors=errors, leakage=leakage)


def decoder(rng, left, right):
    """Hold the candidate decoder error tables fixed, vary the estimated mix."""
    low, high = rng.randint(1, 7), rng.randint(72, 85)
    flat = rng.randint(24, 29)
    rates = [(low, high), (flat, flat), (rng.randint(72, 85), rng.randint(1, 7))]
    options = [f"quiet {a}, noisy {b}" for a, b in rates]
    for target in (left, right):
        noisy = rng.choice(((1, 2), (4, 5, 6), (8, 9))[target])
        quiet = 10 - noisy
        question = (f"Decoder selection. Estimate for {quiet} quiet and {noisy} noisy blocks. "
                    "Each row lists prior errors per 1000 shots in each condition. "
                    "Minimize expected errors across these ten 1000-shot blocks.")
        totals = [quiet * a + noisy * b for a, b in rates]
        work = [f"{quiet}*{a}+{noisy}*{b}={v}" for (a, b), v in zip(rates, totals)]
        yield question, options, totals, work, dict(noisy=noisy, rates=rates)


def generate():
    rng = random.Random(SEED)
    for maker in (readout, pulse, decoder):
        # Balance all six ordered winner transitions per family.
        pairs = list(itertools.permutations(range(3), 2)) * 8
        rng.shuffle(pairs)
        for number, (left, right) in enumerate(pairs):
            group = f"{maker.__name__}-{number:02}"
            for side, (question, opts, costs, work, data) in enumerate(maker(rng, left, right)):
                feasible = [(v, i) for i, v in enumerate(costs) if v is not None]
                best, choice = min(feasible)
                assert choice == (left, right)[side] and costs.count(best) == 1
                prompt = question + "\n" + "\n".join(
                    f"{key}. {value}" for key, value in zip(LETTERS, opts)
                ) + "\nChoose A, B or C. Answer:"
                yield dict(id=f"{group}-{side}", group=group, family=maker.__name__,
                           split="train", prompt=prompt, facts=data, answer=LETTERS[choice],
                           work=" | ".join(f"{k}: {w}" for k, w in zip(LETTERS, work)))


if __name__ == "__main__":
    for item in generate():
        sys.stdout.write(json.dumps(item, sort_keys=True, separators=(",", ":")) + "\n")
