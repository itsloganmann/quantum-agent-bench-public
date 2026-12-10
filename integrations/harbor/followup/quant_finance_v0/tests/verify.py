"""Deterministic public example verifier for option-pricing circuits."""

import argparse
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
from math import exp, isfinite
from pathlib import Path

import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector

from cases import PUBLIC, analytic_price_and_vega

SHOTS = 1024
TRIALS = 128
VEGA_FLOOR = 2.0


def load_builder(path):
    spec = importlib.util.spec_from_file_location("agent_candidate", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.build_circuit


def isolated_builder(path):
    if os.geteuid() != 0:
        raise PermissionError("Isolated verification needs the root verifier entry point")
    worker = Path(__file__).with_name("isolated_candidate.py")
    candidate_path = path.resolve(strict=True)
    if candidate_path != path or not candidate_path.is_file() or candidate_path.stat().st_size > 128 * 1024:
        raise ValueError("Expected a regular, bounded candidate source file")
    candidate_path.chmod(0o644)

    def build(case):
        with tempfile.TemporaryFile(mode="w+") as output:
            subprocess.run(
                [sys.executable, "-I", "-B", str(worker), str(candidate_path)],
                input=json.dumps(case),
                stdout=output,
                stderr=subprocess.DEVNULL,
                cwd="/tmp",
                env={"OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"},
                text=True,
                user=65534,
                group=65534,
                extra_groups=[],
                timeout=25,
                check=True,
            )
            output.seek(0)
            data = output.read(64 * 1024 + 1)
        if len(data) > 64 * 1024:
            raise ValueError("Circuit response is too large")
        response = json.loads(data)
        width = len(case["spot_grid"]).bit_length()
        if response["width"] != width or len(response["gates"]) > 256:
            raise ValueError("Circuit response is out of bounds")
        circuit = QuantumCircuit(width)
        for name, qubits, params in response["gates"]:
            if any(type(wire) is not int or not 0 <= wire < width for wire in qubits):
                raise ValueError("Circuit uses an out-of-range wire")
            if name == "rz" and len(qubits) == len(params) == 1 and isfinite(params[0]):
                circuit.rz(params[0], qubits[0])
            elif name in {"sx", "x"} and len(qubits) == 1 and not params:
                getattr(circuit, name)(qubits[0])
            elif name == "cx" and len(qubits) == 2 and qubits[0] != qubits[1] and not params:
                circuit.cx(*qubits)
            else:
                raise ValueError("Circuit contains an invalid gate")
        return circuit

    return build


def compare(build_circuit, case, seed, *, already_compiled=False):
    bins = len(case["spot_grid"])
    width = bins.bit_length()
    circuit = build_circuit(json.loads(json.dumps(case)))
    if (
        not isinstance(circuit, QuantumCircuit)
        or circuit.num_qubits != width
        or circuit.num_clbits != 0
        or circuit.parameters
        or len(circuit.data) > 256
    ):
        raise ValueError("Expected a small numerical circuit of the prescribed width")
    compiled = circuit if already_compiled else transpile(
        circuit,
        basis_gates=["rz", "sx", "x", "cx"],
        seed_transpiler=20261209,
        optimization_level=2,
    )
    if any(inst.operation.name not in {"rz", "sx", "x", "cx", "barrier"} for inst in compiled.data):
        raise ValueError("Circuit contains nonunitary or unsupported operations")
    values = Statevector.from_instruction(circuit).probabilities()
    index_probabilities = values[:bins] + values[bins:]
    expected_index = np.asarray(case["probabilities"])
    expected_conditional = np.maximum(np.asarray(case["spot_grid"]) - case["strike"], 0)
    expected_conditional /= case["payoff_scale"]
    conditional = np.divide(
        values[bins:],
        index_probabilities,
        out=np.zeros(bins),
        where=index_probabilities > 1e-15,
    )
    index_error = float(np.abs(index_probabilities - expected_index).sum() / 2)
    conditional_error = float(np.abs(conditional - expected_conditional).mean())
    semantics = max(0.0, 1.0 - index_error - conditional_error)
    logical_probability = float(values[bins:].sum())
    if not -1e-12 <= logical_probability <= 1 + 1e-12:
        raise ValueError("Invalid payoff probability")
    scaling = case["discount"] * case["payoff_scale"]
    discrete_price = float(expected_index @ expected_conditional) * scaling
    price_exact, vega = analytic_price_and_vega(case)
    sampled = np.random.default_rng(seed).binomial(SHOTS, np.clip(logical_probability, 0, 1), TRIALS)
    shot_errors = np.abs(sampled * (scaling / SHOTS) - discrete_price)
    mean_abs_error = float(shot_errors.mean())
    accuracy = 1 / (1 + mean_abs_error / max(0.10, scaling * 0.02))
    two_qubit_gates = int(compiled.count_ops().get("cx", 0))
    resources = exp(-max(0, two_qubit_gates - 4) / 20)
    score = semantics * (0.30 + 0.55 * accuracy + 0.15 * resources)
    return {
        "case_id": case["case_id"],
        "score": score,
        "two_qubit_gates": two_qubit_gates,
        "compiled_depth": compiled.depth(),
        "index_total_variation": index_error,
        "conditional_payoff_mae": conditional_error,
        "discrete_price": discrete_price,
        "continuous_price": price_exact,
        "vega_per_unit_volatility": vega,
        "low_vega": vega < VEGA_FLOOR,
        "ideal_circuit_price": logical_probability * scaling,
        "simulated_mean_absolute_price_error": mean_abs_error,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--isolated", action="store_true")
    args = parser.parse_args()
    builder = isolated_builder(args.candidate) if args.isolated else load_builder(args.candidate)
    results = []
    for i, case in enumerate(PUBLIC):
        try:
            result = compare(builder, case, 20261209 + i, already_compiled=args.isolated)
        except Exception as exc:
            result = {"case_id": case["case_id"], "score": 0.0, "error_type": type(exc).__name__}
        results.append(result)
    reward = sum(row["score"] for row in results) / len(PUBLIC)
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "reward.txt").write_text(f"{reward:.12f}\n")
    (args.output / "measurement.json").write_text(
        json.dumps({"reward": reward, "trial_source": "simulated", "cases": results}, indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
