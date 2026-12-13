# European call pricing pilot

**Quantum Agent Bench** · Logan Mann and Pranav Reddy · December 2026

The agent encodes a European call payoff on a synthetic risk-neutral grid. Hidden cases vary strike, maturity, volatility, rates and dividends.

The grader checks the index distribution and conditional payoff probabilities, then measures circuit cost and simulated pricing error. The exact weighted sum on the same grid isolates circuit error. A continuous Black–Scholes–Merton calculation measures grid bias.

[Run the public Harbor examples](../integrations/harbor/followup/quant_finance_v0/)

## Development simulation

The original eight Codex models used the same prompt and High reasoning effort. One code artifact
per model was tested on eight held-out synthetic development cases. Pricing tests drew
128 seeded replicates of 1,024 shots per case. The composite rewards semantic correctness,
finite-shot accuracy and two-qubit cost. A failed circuit earns zero for its case.

| Model | Composite | Valid circuits | Simulated price MAE |
| --- | ---: | ---: | ---: |
| GPT-6.2 Astra | 84.84% | 8/8 | $0.554 |
| GPT-6.2 Sol | 84.84% | 8/8 | $0.554 |
| GPT-6.1 Terra | 42.34% | 8/8 | $9.177 |
| GPT-6.1 Sol | 84.31% | 8/8 | $0.554 |
| GPT-6 Astra | 84.75% | 8/8 | $0.554 |
| GPT-6 Sol | 0.00% | 0/8 | unavailable |
| GPT-6 Luna | 42.34% | 8/8 | $9.177 |
| GPT-5.6 Luna | 42.34% | 8/8 | $9.177 |

We later tested [GPT-6.3 Astra](../data/audits/codex-52-task-effort-scores.csv)
on the same eight simulated cases at two reasoning efforts.

| Reasoning effort | Composite | Valid circuits | Simulated price MAE |
| --- | ---: | ---: | ---: |
| Medium | 32.60% | 8/8 | $4.598 |
| High | 84.84% | 8/8 | $0.554 |

Both submissions produced valid circuits on every case. The High submission
priced the options more accurately on average. With one submission per effort,
we cannot tell how consistently that difference would recur.

GPT-6.2 Astra scored 83.39% at Low and 84.84% at Medium, High and Ultra. GPT-6.2 Sol scored 84.84% at Low, High, Extra-high, Max and Ultra. All nine GPT-6.2 programs produced valid circuits on all eight cases. Each had the same mean absolute price error of $0.554. Astra at Low averaged 10 two-qubit gates per circuit. The other eight programs averaged 7.5 each. The composite includes circuit cost. Astra at Low and High had identical simulated price errors on each case, even though their composite scores differed. With one program per setting, this comparison cannot isolate the effect of reasoning effort.

Across the full 52-task matrix, GPT-6.2 Astra has grades on every task at Low, Medium, High and Ultra. GPT-6.2 Sol has grades on every task at Low, High, Extra-high, Max and Ultra.

The project encoding reference scored 84.31% and the incomplete starter scored 45.40%.
Three outputs used the wrong qubit order for a multiplexed rotation. One called an API
absent from Qiskit 2.2.3. The top two agents in the original panel implemented the same open
Gray-code construction and averaged 7.5 transpiled two-qubit gates versus 8.375 for
the project reference. A seven-case matched simulation excluding the deterministic
zero-payoff grid gave a $0.357 average error for classical Monte Carlo and a $2.452
average error for Qiskit Finance 0.4.1 European-call payoff sampling with rescaling
0.25. That public quantum baseline was evaluated in dollars with its prescribed
decoder. It has a different encoding and is not assigned the composite code score.
The corresponding exact finite-grid prices set the common target for both baseline
estimates. Across all eight cases, the grid and continuous classical price differed by
$0.327 on average in absolute value.

The results measure this synthetic task at a fixed budget. Quantum advantage would
require showing a lower end-to-end resource cost at matched accuracy against a strong
classical method, including state preparation. Direct summation gives the exact answer
on these small grids.

## Physical IQM Garnet run

On December 9, 2026, IQM Garnet executed four circuits on two additional synthetic
option cases, with 1,024 terminal payoff shots per circuit. These cases are
separate from the eight simulator grading cases. We ran the saved GPT-6.2 Astra
implementation and the attributed Qiskit Finance 0.4.1 implementation. We compared
each hardware estimate with the exact classical finite-grid price.

| Synthetic case | Exact grid price | Circuit | Hardware price | 95% shot interval | Absolute price error | Native CZ gates |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| Short-volatility shift | $1.06 | GPT-6.2 Astra | $2.29 | $1.98 to $2.64 | $1.23 | 7 |
| Short-volatility shift | $1.06 | Qiskit Finance | $1.61 | $0.52 to $2.75 | $0.55 | 64 |
| Long-dividend shift | $8.75 | GPT-6.2 Astra | $18.24 | $16.02 to $20.68 | $9.48 | 7 |
| Long-dividend shift | $8.75 | Qiskit Finance | $31.14 | $23.67 to $38.74 | $22.38 | 64 |

Qiskit Finance was closer on the first case, and Astra was closer on the second.
The native circuits used different physical readout qubits and depths. The Wilson
intervals assume independent terminal shots and describe sampling uncertainty
conditional on each circuit and device. They exclude device bias, drift and
finite-grid approximation error. These two cases establish execution on hardware
and illustrate price error. Evidence for quantum advantage would require a larger
comparison with matched accuracy and end-to-end resource accounting. The run
used one included IQM Starter credit.

Results created using IQM Resonance. [IQM Resonance terms](https://resonance.iqm.tech/terms-of-use)
· [Synthetic inputs and runner](../integrations/harbor/followup/quant_finance_v0/#physical-execution)

## Relevant research

- Stamatopoulos et al. established quantum payoff encoding for option pricing and tested
  small circuits on IBM hardware. [Quantum, 2020](https://quantum-journal.org/papers/q-2020-07-06-291/)
- Han et al. derived quantum query reductions under explicit sampling and oracle
  assumptions for portfolio pricing and credit valuation adjustments. [Quantitative Finance, 2026](https://doi.org/10.1080/14697688.2026.2614573)
- Jeon et al. built a quantum Monte Carlo compiler and evaluated it on pricing and risk
  workloads. [OOPSLA, 2026](https://doi.org/10.1145/3839463)
- Slim et al. used functional verification to evaluate model-written quantum programs
  across three frameworks. [ICLR ICBINB workshop, 2026](https://openreview.net/forum?id=F3oZEssoRk)
- Saqur et al. examined how price and implied-volatility objectives respond differently.
  This pilot reports price in dollars and records low-vega cases separately.
  [PIVOT preprint, 2026](https://arxiv.org/abs/2606.17065v1)
