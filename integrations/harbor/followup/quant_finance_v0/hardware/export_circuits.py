"""Prepare matched, synthetic finance circuits without hardware credentials."""

import argparse
import json
from pathlib import Path

from qiskit import transpile

from cases import make_case
from public_baselines import classical_discrete, public_quantum
from verify import load_builder

DEMO = [
    make_case("short-volatility-shift", 108.0, 0.23, 0.17, 0.045, 0.01, 4),
    make_case("long-dividend-shift", 97.0, 1.7, 0.26, 0.015, 0.08, 4),
]


def encode(circuit, payoff, name, offset, multiplier):
    compiled = transpile(
        circuit, basis_gates=["rz", "sx", "x", "cx"], seed_transpiler=20261209, optimization_level=2
    )
    gates = []
    for instruction in compiled.data:
        op = instruction.operation
        if op.name not in {"rz", "sx", "x", "cx"}:
            raise ValueError(f"Unexpected instruction {op.name}")
        gates.append({
            "gate": op.name,
            "qubits": [compiled.find_bit(qubit).index for qubit in instruction.qubits],
            "parameters": [float(parameter) for parameter in op.params],
        })
    return {
        "name": name,
        "width": compiled.num_qubits,
        "payoff_qubit": payoff,
        "gates": gates,
        "price_offset": offset,
        "price_multiplier": multiplier,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    builder = load_builder(args.candidate)
    cases = []
    for i, case in enumerate(DEMO):
        agent = builder(case)
        reference = public_quantum(case)
        discount = case["discount"]
        ref_offset = float(reference.post_processing(0.0)) * discount
        ref_multiplier = float(reference.post_processing(1.0)) * discount - ref_offset
        agent_encoded = encode(agent, agent.num_qubits - 1, f"agent_{i}", 0, case["payoff_scale"] * discount)
        ref_encoded = encode(reference.state_preparation, reference.objective_qubits[0],
                             f"public_reference_{i}", ref_offset, ref_multiplier)
        cases.append({
            "case_id": case["case_id"],
            "exact_discrete_price": classical_discrete(case),
            "circuits": [agent_encoded, ref_encoded] if i == 0 else [ref_encoded, agent_encoded],
        })
    args.output.write_text(json.dumps({"shots_per_circuit": 1024, "cases": cases}, indent=2) + "\n")


if __name__ == "__main__":
    main()
