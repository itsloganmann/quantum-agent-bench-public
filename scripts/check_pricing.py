# /// script
# requires-python = "==3.12.*"
# dependencies = ["qiskit==2.2.3", "numpy==2.2.6", "scipy==1.15.3"]
# ///
"""Check the two public pricing examples with uv run --script scripts/check_pricing.py."""

import sys
import unittest
from math import asin, sqrt
from pathlib import Path

from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import StatePreparation

# Use only the checked-in reference and the public Harbor task's scoring function.
TASK = Path(__file__).resolve().parents[1] / "tasks" / "european-call-pricing-v0"
sys.path[:0] = [str(TASK / "solution"), str(TASK / "tests")]
from candidate import build_circuit
from cases import PUBLIC
from verify import compare


def mean_payoff(case):
    return sum(
        p * max(spot - case["strike"], 0.0)
        for p, spot in zip(case["probabilities"], case["spot_grid"], strict=True)
    )


def price_only(case):
    """Preserve the index distribution but give every bin the same payoff probability."""
    bits = len(case["spot_grid"]).bit_length() - 1
    circuit = QuantumCircuit(bits + 1)
    circuit.append(StatePreparation([sqrt(p) for p in case["probabilities"]]), range(bits))
    circuit.ry(2 * asin(sqrt(mean_payoff(case) / case["payoff_scale"])), bits)
    return circuit


def swapped_bins(case):
    """Swap two zero-payoff bins, keeping all conditional payoffs and the price intact."""
    weights = case["probabilities"].copy()
    weights[0], weights[1] = weights[1], weights[0]
    return build_circuit({**case, "probabilities": weights})


def compiled(builder):
    def build(case):
        return transpile(
            builder(case),
            basis_gates=["rz", "sx", "x", "cx"],
            seed_transpiler=20261209,
            optimization_level=2,
        )

    return build


class PricingTest(unittest.TestCase):
    def test_same_price_different_index_probabilities(self):
        for i, case in enumerate(PUBLIC):
            with self.subTest(case=case["case_id"]):
                self.assertLessEqual(case["spot_grid"][1], case["strike"])
                first, second = case["probabilities"][:2]
                self.assertNotEqual(first, second)
                seed = 20261209 + i
                reference = compare(compiled(build_circuit), case, seed)
                swapped = compare(compiled(swapped_bins), case, seed)
                target = case["discount"] * mean_payoff(case)
                for result in (reference, swapped):
                    self.assertAlmostEqual(result["ideal_circuit_price"], target, places=10)
                    self.assertAlmostEqual(result["conditional_payoff_mae"], 0, places=10)

                # With the same sampling error and gate cost, only the index penalty changes.
                for key in ("simulated_mean_absolute_price_error", "two_qubit_gates"):
                    self.assertEqual(swapped[key], reference[key])
                moved = abs(first - second)
                self.assertAlmostEqual(swapped["index_total_variation"], moved, places=10)
                self.assertGreater(reference["score"], 0)
                self.assertAlmostEqual(
                    swapped["score"], reference["score"] * (1 - moved), places=10
                )

    def test_same_price_different_conditional_payoffs(self):
        self.assertEqual({len(case["spot_grid"]) for case in PUBLIC}, {4, 8})
        for i, case in enumerate(PUBLIC):
            with self.subTest(case=case["case_id"]):
                seed = 20261209 + i
                reference = compare(compiled(build_circuit), case, seed)
                constant = compare(compiled(price_only), case, seed)
                mean = mean_payoff(case)
                target = case["discount"] * mean
                for result in (reference, constant):
                    self.assertAlmostEqual(result["index_total_variation"], 0, places=10)
                    self.assertAlmostEqual(result["discrete_price"], target, places=10)
                    self.assertAlmostEqual(result["ideal_circuit_price"], target, places=10)

                # Per-bin error weights bins equally even when their probabilities differ.
                errors = [abs(max(s - case["strike"], 0.0) - mean) for s in case["spot_grid"]]
                expected = sum(errors) / (len(errors) * case["payoff_scale"])
                self.assertAlmostEqual(reference["conditional_payoff_mae"], 0, places=10)
                self.assertAlmostEqual(constant["conditional_payoff_mae"], expected, places=10)
                self.assertLess(constant["score"], reference["score"])


if __name__ == "__main__":
    unittest.main()
