"""Generate practice observations and separate reference outcomes."""

import hashlib
import itertools
import math

import numpy as np
import stim

PATTERNS = tuple("".join(map(str, row)) for row in itertools.product((0, 1), repeat=3))


def rng(seed, suffix):
    digest = hashlib.sha256(f"{seed}/{suffix}".encode()).digest()
    return np.random.default_rng(int.from_bytes(digest[:8], "big"))


def detector_transfer(data, verify):
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_z",
        distance=3,
        rounds=3,
        after_clifford_depolarization=0.025,
        before_measure_flip_probability=0.03,
    )
    visible, held_out = {}, {}
    neighborhoods = ((1, (5, 13, 6)), (3, (7, 15, 23)), (4, (12, 5, 1)), (16, (8, 20, 17)))
    for i, (target, remaining) in enumerate(neighborhoods, 1):
        train = circuit.compile_detector_sampler(seed=int(data.integers(1, 2**32))).sample(80000)
        test = circuit.compile_detector_sampler(seed=int(verify.integers(1, 2**32))).sample(80000)
        layout = data.permutation(len(remaining))
        xor = int(data.integers(8))

        def buckets(block, target=target, remaining=remaining, layout=layout, xor=xor):
            labels = block[:, target].astype(np.int64)
            wire = (
                sum(
                    block[:, remaining[src]].astype(np.int64) << (2 - dst)
                    for dst, src in enumerate(layout)
                )
                ^ xor
            )
            return np.bincount(labels * 8 + wire, minlength=16).reshape(2, 8)

        training, evaluation = buckets(train), buckets(test)
        fresh = evaluation / evaluation.sum(axis=1, keepdims=True)
        visible[f"D{i}"] = {
            str(label): {symbol: int(training[label, j]) for j, symbol in enumerate(PATTERNS)}
            for label in (0, 1)
        }
        for j, symbol in enumerate(PATTERNS):
            weight = float(fresh[:, j].sum()) / len(neighborhoods) / 2
            reward = [float(fresh[c, j]) / float(fresh[:, j].sum()) for c in (0, 1)]
            held_out[f"D{i}{symbol}"] = {
                "rewards": dict(zip(("0", "1"), reward, strict=True)),
                "weight": weight,
            }
    return visible, held_out


def generate(task, seed):
    if task != "detector-transfer-v4":
        raise ValueError("Wrong probe for this package")
    visible, private = detector_transfer(
        rng(seed, task + "/calibration"), rng(seed, task + "/grading")
    )
    if any(
        not math.isfinite(value) for case in private.values() for value in case["rewards"].values()
    ):
        raise ValueError("Every independent reward must be finite")
    if not math.isclose(math.fsum(case["weight"] for case in private.values()), 1):
        raise ValueError("The case weights do not sum to one")
    return {"task": task, "cases": visible}, {"task": task, "cases": private}
