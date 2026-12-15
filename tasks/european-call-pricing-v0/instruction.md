# European call pricing on a small quantum circuit

A risk team wants to know whether a quantum payoff circuit stays accurate after the strike,
maturity, volatility, rates and dividends move beyond its initial examples. Repair the pricing
circuit in `/app/candidate.py`. Its public input format is in `/app/example.json`.

Implement `build_circuit(case)` and return a Qiskit QuantumCircuit. The case contains sorted,
equally spaced terminal prices and corresponding risk-neutral probabilities. There are 4 or 8 bins.
Bin index uses little-endian ordering. Allocate one qubit per index bit followed by exactly one
payoff qubit. Prepare the index amplitudes from the case probabilities. Encode
`max(terminal_price - strike, 0) / case["payoff_scale"]` as the conditional probability of the
payoff qubit being 1. The payoff scale bounds all positive payoffs. Use unitary gates with numerical
parameters so the circuit can be compiled for hardware. The verifier performs the final measurement.
Use no resets, measurements, postselection, extra qubits or classical bits. Aim for shallow circuits
with few two-qubit gates. The hardware operator adds one terminal measurement and multiplies the
observed fraction of ones by the payoff scale and the provided discount factor.

The verifier checks the index probabilities and individual conditional payoff probabilities,
prices the supplied evaluation cases through repeated finite-shot trials, and counts transpiled two-qubit gates.
Computing the final expected value classically and encoding that value on an independent qubit
would not satisfy the per-bin encoding requirement. Submit the Python implementation.
