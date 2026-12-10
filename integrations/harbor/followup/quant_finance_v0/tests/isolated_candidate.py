"""Execute submitted source with restricted privilege and emit numerical gates."""

import importlib.util
import json
import resource
import sys

from qiskit import QuantumCircuit, transpile


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
    resource.setrlimit(resource.RLIMIT_FSIZE, (256 * 1024, 256 * 1024))
    spec = importlib.util.spec_from_file_location("agent_candidate", sys.argv[1])
    agent = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(agent)
    case = json.load(sys.stdin)
    circuit = agent.build_circuit(case)
    if (
        not isinstance(circuit, QuantumCircuit)
        or circuit.num_qubits != len(case["spot_grid"]).bit_length()
        or circuit.num_clbits
        or circuit.parameters
        or len(circuit.data) > 256
    ):
        raise ValueError("Expected a small numerical unitary circuit")
    compiled = transpile(circuit, basis_gates=["rz", "sx", "x", "cx"],
                         seed_transpiler=20261209, optimization_level=2)
    print(json.dumps({
        "width": compiled.num_qubits,
        "gates": [
            [inst.operation.name, [compiled.find_bit(q).index for q in inst.qubits],
             [float(p) for p in inst.operation.params]]
            for inst in compiled.data if inst.operation.name != "barrier"
        ],
    }, allow_nan=False))


if __name__ == "__main__":
    main()
