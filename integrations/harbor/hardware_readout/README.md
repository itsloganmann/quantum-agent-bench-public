# Hardware readout task

The operator runs one hardware job on one physical qubit. The acquisition supports IQM Resonance Garnet and IBM Quantum Open Plan. For each shot, the circuit prepares a labeled state and records three sequential classical bits in separate registers. The model sees calibration counts and submits a rule for deciding the original preparation from the three bits. The verifier applies the rule to separate hardware shots. The score is the mean accuracy across the two preparations.

This task measures assignment relative to the intended preparation. Errors can include imperfect preparation, readout and relaxation during the repeated measurements. The experiment does not establish that repeat measurements are independent, that physical drift occurred, or which hardware mechanism caused a particular mismatch. Preset publication order separates the two splits by submitted circuit instance. Claims about acquisition timing require additional evidence.

## Operator procedure

1. Confirm the selected provider's included allocation and publication terms. Pass the IQM key in `IQM_TOKEN`. For IBM, use a verified `us-east` Open Plan instance and set `QAB_IBM_API_KEY` and `QAB_IBM_OPEN_INSTANCE`.
2. Run `preflight` for the selected backend and physical qubit. Select the qubit before seeing these data. Record the choice and the expected relative performance of first read, majority vote and calibrated lookup.
3. Run `submit` once into a new private archive directory. The job has four fixed publications of 1,024 shots. The IBM route also sets a 60-second execution cap. On an interrupted dispatch, use the sealed circuit request or IBM job tag to find the original job. Keep the same job and archive.
4. Run `collect` against the recorded job, then create the private Harbor bundle. Put only the sealed calibration observations and task instructions into the model context.
5. Run GPT-6.2 Astra and GPT-6.2 Sol at high reasoning effort. Recheck the known-method baselines and endpoint scores before release. Review missing credit from the grader check back to the exact submitted pattern decision. Record where the captured trajectory establishes the reasoning and where it does not.

Run from the research repository using `uv`, with the verified physical qubit and a new private archive. Keep the archive outside the public export.

### IQM Resonance Garnet

```sh
uv run --with 'iqm-client==37.0.0' python integrations/harbor/hardware_readout/capture_iqm.py preflight QB1 /private/operator/archive
uv run --with 'iqm-client==37.0.0' python integrations/harbor/hardware_readout/capture_iqm.py submit QB1 /private/operator/archive
uv run --with 'iqm-client==37.0.0' python integrations/harbor/hardware_readout/capture_iqm.py collect QB1 /private/operator/archive
uv run python integrations/harbor/hardware_readout/pack.py /private/operator/archive /private/operator/bundle
```

Replace `QB1` with the calibrated physical qubit selected during preflight. Garnet measures the same qubit three times with separate keys and an intervening barrier. Record the exact native request before submitting and match the provider's returned payload after completion. Public use of IQM results follows the account terms and includes the attribution “created using IQM Resonance”. Keep service operation and performance metadata private. [IQM integration guide](https://docs.iqm.tech/iqm-client/integration_guide.html)

### IBM Quantum Open Plan

Replace the backend and physical qubit with the verified selections.

```sh
uv run --with 'qiskit==2.6.3' --with 'qiskit-ibm-runtime==0.52.1' \
  python integrations/harbor/hardware_readout/capture_ibm.py preflight BACKEND QUBIT /private/operator/archive
uv run --with 'qiskit==2.6.3' --with 'qiskit-ibm-runtime==0.52.1' \
  python integrations/harbor/hardware_readout/capture_ibm.py submit BACKEND QUBIT /private/operator/archive
uv run --with 'qiskit==2.6.3' --with 'qiskit-ibm-runtime==0.52.1' \
  python integrations/harbor/hardware_readout/capture_ibm.py collect BACKEND QUBIT /private/operator/archive
uv run python integrations/harbor/hardware_readout/pack.py /private/operator/archive /private/operator/bundle
```

The collector records the job identity, quantum processor, physical layout, circuit file hash, result indices, requested and returned shots, execution timestamps, and positive QPU usage. The circuit separates preparation labels by publication. The verifier uses the joint bit pattern from the same shot. A synthetic fixture exercises the pipeline offline and carries the separate `synthetic-ci` source label. A hardware-classified run requires a job on a physical device with a provider receipt and the matching private archive.

[Open Plan](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-platform/plans-overview) · [Mid-circuit measurements](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/execute-dynamic-circuits) · [Sampler results](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/sampler-input-output) · [Provider job metrics](https://quantum.cloud.ibm.com/docs/en/api/qiskit-runtime-rest/tags/jobs)

## Discordant measurements

The revised task asks how likely the initial preparation was 1 when the three readings disagree. Each model sees counts from the calibration circuit instances and gives six probabilities. The verifier scores them on separate circuit instances using 1 minus mean squared probability error. The two preparations receive equal weight.

A second run on the physical Garnet processor produced 8,192 shots, created using IQM Resonance. The calibration instances contained 223 discordant shots. The grading instances contained 200. At high reasoning effort, GPT-6.2 Astra scored **89.9%** and GPT-6.2 Sol scored **89.8%**. A fixed probability of 0.5 scored 75.0%, copying the first read scored 84.1%, and a smoothed lookup fitted to the calibration counts scored 89.8%. The original 98.9% scores above measure assignment accuracy across all patterns. [Revised task](discordant/task/instruction.md) · [Verified scores](discordant/results.json)

The two rollouts yielded 12 probability checks with lost credit. Each check was linked to the corresponding probability in the submitted answer. The measured pattern overlap accounted for most of the loss in both rollouts. Multiple preparations can give the same pattern. The records establish the submitted probabilities and their scores. [Scoring code](discordant/verify.py)

To export, the operator provides a sealed directory with calibration counts, grading counts, and their hashes. Each split must have at least 20 discordant shots per preparation. Only calibration counts go in the agent image. Harbor 0.27.0 replayed the calibration lookup and an empty submission with zero exceptions. [Harbor export script](discordant/pack.py)

## Readout of overlapping physical preparations

Two different pulses prepared partially overlapping quantum states on one qubit of the real IQM Garnet chip. The labels describe which circuit ran. Each circuit measured the qubit three times. In the ideal circuit, the two pulses give a first-read 1 with probabilities of 33% and 67%. The two settings swap which label goes with which pulse. The model learns the label for each read pattern from calibration counts. The grader checks balanced accuracy on separate shots.

One fresh job created using IQM Resonance provided 4,096 calibration shots and 4,096 test shots. GPT-6.2 Astra scored **65.7%** and GPT-6.2 Sol scored **65.7%**. A single constant label would score 50.0%. The best choice on the observed test patterns would score 65.8%.

The two pulse states can give the same readings. That overlap contributes to the lost credit even when the model picks the most frequent label. The score includes all observed read patterns.

[Task](weak_preparation/task/instruction.md) · [Native circuits](weak_preparation/circuits.py) · [Verifier](weak_preparation/verify.py) · [Results](weak_preparation/results.json)
