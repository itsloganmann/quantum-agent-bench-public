"""Project reference for the ideal conditional payoff encoding."""

from math import asin, sqrt

from qiskit import QuantumCircuit
from qiskit.circuit.library import StatePreparation, UCRYGate


def build_circuit(case):
    bins = len(case["spot_grid"])
    index_qubits = bins.bit_length() - 1
    circuit = QuantumCircuit(index_qubits + 1)
    amplitudes = [sqrt(probability) for probability in case["probabilities"]]
    circuit.append(StatePreparation(amplitudes), range(index_qubits))
    angles = [
        2 * asin(sqrt(max(spot - case["strike"], 0.0) / case["payoff_scale"]))
        for spot in case["spot_grid"]
    ]
    circuit.append(UCRYGate(angles), [index_qubits, *range(index_qubits)])
    return circuit
