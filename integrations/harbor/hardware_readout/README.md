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

[Task instructions](task/instruction.md) · [IQM Resonance circuit documentation](https://docs.iqm.tech/iqm-client/integration_guide.html)

## Run a fresh hardware evaluation

The repository includes the [task contract](task/task.toml), [native circuit collector](capture_iqm.py), [Harbor packager](pack.py), and [deterministic grader](verify.py). The published percentages use one fixed acquisition. The account, API key and shot records from that acquisition stay private. The commands below create a new acquisition on your own account. Fresh hardware measurements can give different scores.

Use authorized access to IQM Resonance Garnet. Confirm your project's available credits and set `IQM_TOKEN` securely in the local operator environment using the [provider's authentication instructions](https://docs.iqm.tech/iqm-client/integration_guide.html#authentication). Select an eligible physical qubit ahead of the run. Use separate, new private paths for the job archive and Harbor bundle. The submit command starts a real QPU job and can use account credits. Run it once and retain the returned job identity.

From this directory, with Python 3.12, `uv` and a local Docker engine:

```sh
uv run --with 'iqm-client==37.0.0' python capture_iqm.py preflight QB1 /private/operator/archive
uv run --with 'iqm-client==37.0.0' python capture_iqm.py submit QB1 /private/operator/archive
uv run --with 'iqm-client==37.0.0' python capture_iqm.py collect QB1 /private/operator/archive
uv run python pack.py /private/operator/archive /private/operator/bundle
uvx --from 'harbor==0.27.0' harbor run -p /private/operator/bundle/tasks -a oracle -n 1
uvx --from 'harbor==0.27.0' harbor run -p /private/operator/bundle/tasks -a nop -n 1
```

Replace `QB1` and the private paths with your selections. The oracle in Harbor runs the lookup fitted from the calibration data. Its reward is the measured accuracy on the new holdout. For model evaluation, give the model the instructions and only `environment/observations.json`, then grade its submitted JSON against the verifier's sealed reference. Model calls need no QPU credentials.
