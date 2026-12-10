# European call pricing on a small quantum circuit

This is the public-example Harbor package for the Quantum Agent Bench pricing pilot.
It includes two runnable public contracts and the same scoring method as the private
eight-case development panel. Public example scores have a different denominator and
should be labeled separately.

    harbor trials start -p integrations/harbor/followup/quant_finance_v0 -a oracle

Harbor 0.8.0 transfers the solution source into a separate no-network verifier.
The candidate runs in a non-root process and the score is computed from its validated
numerical circuit by the trusted verifier.

The Oracle source is the project reference. Another comparison directly calls
Qiskit Finance 0.4.1’s `EuropeanCallPricing` class, distributed by Qiskit under
Apache-2.0. The class’s post-processing converts the measured objective probability
to estimated undiscounted payoff. The application multiplies by the discount factor.
The classical comparisons evaluate the exact finite-grid weighted sum and the continuous
Black–Scholes–Merton formula. They also include matched-budget classical Monte Carlo.

Run the simulated public comparison with Python 3.12, Qiskit 2.2.3, Qiskit Finance 0.4.1,
NumPy 2.2.6 and SciPy 1.15.3.

    python tests/public_baselines.py baselines.json

## Physical execution

The public synthetic circuit bundle contains two dedicated hardware cases with separate
model and public-reference circuits, for four circuits total. A fresh quantum execution
requires the operator’s own authorized access and applicable credits. Provider authentication
belongs in the trusted process, beyond the Harbor agent and verifier. Install
`iqm-client==37.0.0` alongside Qiskit 2.2.3 for the adapter.

    python hardware/run_garnet.py prepare physical-run --spec hardware/synthetic-circuits.json
    python hardware/run_garnet.py submit physical-run
    python hardware/run_garnet.py collect physical-run

The prepare step seals a native payload and reports circuit resources locally. The other
commands use the same sealed payload and reconcile the job ID recorded on submission.
Re-check the backend, included balance and any provider access terms before execution.
Results report interval and error in dollars. The Wilson intervals estimate shot uncertainty
conditional on the device and circuit. They do not account for device bias or representation error.

[Pricing pilot measurements and sources](../../../../docs/quant-finance-pilot.md)
