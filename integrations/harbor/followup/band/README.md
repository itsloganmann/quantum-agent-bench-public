# Showcase tasks calibrated to 60–70%

GPT-6.2 Astra and GPT-6.2 Sol each ran one high-effort rollout per task on fresh simulator cases. Both models scored within 60–70% on all five tasks.

| Task | GPT-6.2 Astra | GPT-6.2 Sol | Best outcome on those cases |
| --- | ---: | ---: | ---: |
| [Pulse-search budget](tasks/pulse-budget-v4/instruction.md) | 66.8% | 66.8% | 66.8% |
| [Missing detector recovery](tasks/detector-transfer-v4/instruction.md) | 66.0% | 66.0% | 66.0% |
| [Readout threshold](tasks/readout-window-v3/instruction.md) | 66.8% | 66.8% | 67.1% |
| [Robust pulse retune](tasks/pulse-retune-v4/instruction.md) | 66.7% | 66.7% | 66.7% |
| [Post-quantum migration rehearsal](tasks/pqc-migration-v5/instruction.md) | 66.6% | 66.6% | 66.6% |

The scores measure independent outcomes. They include the probability a valid search meets its budget, balanced classification of missing detector events and qubit states, the rate of acceptable pulse fidelity, and the readiness rate for compatible fictional migration schedules. The best-outcome column shows the best available choices on the realized test data. This quantifies loss from uncertainty and operating conditions even when a model chooses the best option. The panel made the same selections or tied in total reward on these five tasks.

Both models achieved the best observed score on four tasks. On readout, the threshold choices lost 0.22 percentage points relative to the best observed thresholds. The [failure analysis](failure-analysis.json) reports the loss that remains under the best observed action and the extra loss from each submitted action.

All 192 checks with lost credit were linked to decisions in the final responses. Harbor 0.27.0 reproduced the reference and empty-submission checks for all five tasks with zero infrastructure errors. [Verified scores](results.json)

Run the [export script](export.py) with a new private 32-byte hexadecimal seed and a split name. The agent container sees a calibration observation file. The independent outcomes stay inside the verifier container. The generator uses NumPy and Stim. Subsequent rollouts on new simulator cases have their own score receipts. [Earlier showcase versions](../README.md)
