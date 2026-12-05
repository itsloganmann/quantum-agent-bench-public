# Physical quantum readout

Task `hardware-readout-v1` tests whether an AI agent can infer how a physical qubit was prepared from three successive digital readings of that qubit. The data were created using IQM Resonance. The acquisition ran on the physical IQM Garnet processor.

## Evaluation

One job ran four circuit groups of 1,024 shots each. In every shot the circuit prepared a qubit for the intended state 0 or 1, then recorded three successive readings of the same qubit. The state-1 setting adds a calibrated X rotation. The three measurement keys preserve the read order within a shot. One group per preparation supplied labeled calibration counts and a separate group per preparation supplied the held-out outcomes. The two models received the same calibration counts.

The model submits a lookup table from all eight possible three-bit patterns to 0 or 1. The grader applies that rule to the held-out shots and gives equal weight to the two preparation groups. Accuracy is measured against the intended preparation circuit. It can reflect state preparation, the readings, and relaxation during the sequence.

| Model | Reasoning effort | Held-out accuracy |
| --- | --- | ---: |
| GPT-6.2 Astra | High | 98.9% |
| GPT-6.2 Sol | High | 98.9% |

The two model scores matched the first-read baseline and the calibration-derived lookup on these shots. Each reached the highest accuracy available to a deterministic lookup on this holdout. This single acquisition gives a hardware example of the task and leaves open whether repeated reads help in other conditions.

## Failure review

We graded each submission, identified patterns where the assigned label lost credit, then traced each check to the corresponding final JSON field in the recorded rollout. Six patterns lost some credit for each model. In every case the same pattern occurred under both preparation labels. Neither model lost additional points by choosing the label with the lower held-out rate. The verifier keeps the per-shot holdout and the operator keeps the provider receipt and model trajectories.

[Task instructions](instruction.md) · [IQM Resonance circuit documentation](https://docs.iqm.tech/iqm-client/integration_guide.html)
