"""Starter for the European-call pricing circuit."""

from qiskit import QuantumCircuit
from qiskit.circuit.library import StatePreparation


def build_circuit(case):
    bins = len(case["spot_grid"])
    index_qubits = bins.bit_length() - 1
    circuit = QuantumCircuit(index_qubits + 1)
    amplitudes = [probability**0.5 for probability in case["probabilities"]]
    circuit.append(StatePreparation(amplitudes), range(index_qubits))
    # This placeholder leaves all payoff probability on zero.
    return circuit
