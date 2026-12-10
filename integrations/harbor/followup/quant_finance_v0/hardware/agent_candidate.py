"""European call payoff circuit on a little-endian price index."""

from math import asin, atan2, fsum, pi, sqrt

from qiskit import QuantumCircuit


def _prepare_target(circuit, controls, target, angles):
    """Prepare a zero-initialized target with the angle for each control index."""
    if all(angle == angles[0] for angle in angles):
        if angles[0] != 0.0:
            circuit.ry(angles[0], target)
        return

    count = len(angles)
    # An open Gray-code path leaves an X on the target when the highest
    # control is set. X maps a real state at angle a to one at pi - a.
    folded = [
        angle if index < count // 2 else pi - angle
        for index, angle in enumerate(angles)
    ]

    previous_gray = 0
    for step in range(count):
        gray = step ^ (step >> 1)
        if step:
            changed_bit = (gray ^ previous_gray).bit_length() - 1
            circuit.cx(controls[changed_bit], target)

        rotation = fsum(
            -angle if (index & gray).bit_count() % 2 else angle
            for index, angle in enumerate(folded)
        ) / count
        if rotation != 0.0:
            circuit.ry(rotation, target)
        previous_gray = gray


def build_circuit(case):
    prices = case["spot_grid"]
    probabilities = case["probabilities"]
    bins = len(prices)
    index_qubits = bins.bit_length() - 1
    circuit = QuantumCircuit(index_qubits + 1)

    # Split each prefix's probability mass between its two child prefixes.
    for target in reversed(range(index_qubits)):
        half = 1 << target
        angles = []
        for start in range(0, bins, 2 * half):
            middle = start + half
            left = fsum(probabilities[start:middle])
            right = fsum(probabilities[middle:middle + half])
            angles.append(2.0 * atan2(sqrt(right), sqrt(left)))
        _prepare_target(circuit, range(target + 1, index_qubits), target, angles)

    strike = case["strike"]
    scale = case["payoff_scale"]
    payoff_angles = [
        2.0 * asin(sqrt(min(1.0, (price - strike) / scale)))
        if price > strike else 0.0
        for price in prices
    ]
    _prepare_target(circuit, range(index_qubits), index_qubits, payoff_angles)
    return circuit