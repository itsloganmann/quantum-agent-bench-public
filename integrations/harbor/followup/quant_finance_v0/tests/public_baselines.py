"""Independent classical references and the public Qiskit Finance quantum comparison."""

import argparse
import json
from math import sqrt
from pathlib import Path
from time import perf_counter

import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import StatePreparation
from qiskit.quantum_info import Statevector
from qiskit_finance.applications import EuropeanCallPricing

from cases import PUBLIC, analytic_price_and_vega
from verify import SHOTS, TRIALS

RESCALING = 0.25


def classical_discrete(case):
    return case["discount"] * sum(
        p * max(spot - case["strike"], 0.0)
        for p, spot in zip(case["probabilities"], case["spot_grid"], strict=True)
    )


def public_quantum(case):
    grid = case["spot_grid"]
    index_qubits = len(grid).bit_length() - 1
    # In an entirely out-of-the-money finite support, apply the exact zero-support branch.
    if case["strike"] >= grid[-1]:
        return None
    if case["strike"] < grid[0]:
        raise ValueError("The public class's hinge must lie in the discrete grid")
    state = QuantumCircuit(index_qubits)
    state.append(StatePreparation([sqrt(p) for p in case["probabilities"]]), range(index_qubits))
    app = EuropeanCallPricing(index_qubits, case["strike"], RESCALING, (grid[0], grid[-1]), state)
    return app.to_estimation_problem()


def run(case, seed):
    start = perf_counter()
    for _ in range(1000):
        discrete = classical_discrete(case)
    microseconds = (perf_counter() - start) * 1000
    continuous, vega = analytic_price_and_vega(case)
    result = {
        "case_id": case["case_id"],
        "discrete_price": discrete,
        "continuous_price": continuous,
        "discrete_reference_mean_microseconds": microseconds,
        "vega_per_unit_volatility": vega,
    }
    rng = np.random.default_rng(seed)
    sampled = rng.multinomial(SHOTS, case["probabilities"], size=TRIALS)
    payoffs = np.maximum(np.asarray(case["spot_grid"]) - case["strike"], 0)
    classical_mc = np.sum(sampled * payoffs, axis=1) * case["discount"] / SHOTS
    result["classical_mc_simulated_mean_absolute_price_error"] = float(np.abs(classical_mc - discrete).mean())
    if case["strike"] < case["spot_grid"][0]:
        result["public_quantum_status"] = "strike outside supported lower bound"
        return result

    problem = public_quantum(case)
    if problem is None:
        result["public_quantum_status"] = "deterministic zero from grid support"
        result["public_quantum_ideal_circuit_price"] = 0.0
        return result
    circuit = problem.state_preparation
    p_one = Statevector.from_instruction(circuit).probabilities(problem.objective_qubits)[1]
    simulated = rng.binomial(SHOTS, p_one, TRIALS) / SHOTS
    prices = np.asarray([problem.post_processing(float(p)) * case["discount"] for p in simulated])
    compiled = transpile(circuit, basis_gates=["rz", "sx", "x", "cx"], seed_transpiler=20261209,
                         optimization_level=2)
    result["public_quantum_status"] = "simulated"
    result["public_quantum_ideal_circuit_price"] = problem.post_processing(float(p_one)) * case["discount"]
    result["public_quantum_simulated_mean_absolute_price_error"] = float(np.abs(prices - discrete).mean())
    result["public_quantum_compiled_depth"] = compiled.depth()
    result["public_quantum_compiled_two_qubit_gates"] = int(compiled.count_ops().get("cx", 0))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = [run(case, 20261209 + i) for i, case in enumerate(PUBLIC)]
    args.output.write_text(json.dumps(rows, indent=2) + "\n")
