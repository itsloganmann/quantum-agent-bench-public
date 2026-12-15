# Find a task

[Control pulses](#control-pulses) · [Error correction](#error-correction) · [Readout](#readout) · [Other tasks](#other-tasks) · [Harbor packages](#harbor-packages)

Each of the **49 active versions** appears once. The score links point to the model and effort records for that version. Blank scores indicate missing or unscored attempts.

**22 versions have public source.** Open the instruction, grader and simulation or replay links in the same row. The 18 window tasks use two shared instructions with different observations. The other 27 lack complete public source here. Their rows link to results and any available analyses. A dash means the exact component is unavailable here. The older readout example and decoder studies use different cases.

## Control pulses

| Task | Version or condition | Instruction | Grader | Simulator or data | Results |
|---|---|---|---|---|---|
| [Control pulses 01](../integrations/harbor/followup/operating_windows/README.md#original-pulse-tasks-at-high-effort) | Original | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L2-L53) |
| [Control pulses 02](../integrations/harbor/followup/operating_windows/README.md#original-pulse-tasks-at-high-effort) | Original | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L54-L105) |
| Control pulses 03 | [Mixed device v3](../integrations/harbor/followup/operating_windows/README.md#separate-mixed-device-pulse-comparison) | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L106-L157) |
| Control pulses 04 | Rotation angle · v2 | [Pulse](#pulse-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Drive](../integrations/harbor/followup/operating_windows/fixtures.py#L81) | [scores](../data/audits/codex-52-task-effort-scores.csv#L158-L209) |
| Control pulses 05 | Drive phase · v2 | [Pulse](#pulse-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Drive](../integrations/harbor/followup/operating_windows/fixtures.py#L81) | [scores](../data/audits/codex-52-task-effort-scores.csv#L210-L261) |
| Control pulses 06 | [Mixed device v3](../integrations/harbor/followup/operating_windows/README.md#separate-mixed-device-pulse-comparison) | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L262-L313) |
| Control pulses 07 | Detuning · v2 | [Pulse](#pulse-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Drive](../integrations/harbor/followup/operating_windows/fixtures.py#L81) | [scores](../data/audits/codex-52-task-effort-scores.csv#L314-L365) |
| [Control pulses 08](../integrations/harbor/followup/operating_windows/README.md#original-pulse-tasks-at-high-effort) | Original | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L366-L417) |
| [Control pulses 09](../integrations/harbor/followup/operating_windows/README.md#original-pulse-tasks-at-high-effort) | Original | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L418-L469) |
| Control pulses 10 | Angle and phase · v2 | [Pulse](#pulse-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Drive](../integrations/harbor/followup/operating_windows/fixtures.py#L81) | [scores](../data/audits/codex-52-task-effort-scores.csv#L470-L521) |
| Control pulses 11 | Angle and detuning · v2 | [Pulse](#pulse-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Drive](../integrations/harbor/followup/operating_windows/fixtures.py#L81) | [scores](../data/audits/codex-52-task-effort-scores.csv#L522-L573) |
| Control pulses 12 | Phase and detuning · v2 | [Pulse](#pulse-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Drive](../integrations/harbor/followup/operating_windows/fixtures.py#L81) | [scores](../data/audits/codex-52-task-effort-scores.csv#L574-L625) |
| Control pulses 13 | Three-axis drive · v2 | [Pulse](#pulse-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Drive](../integrations/harbor/followup/operating_windows/fixtures.py#L81) | [scores](../data/audits/codex-52-task-effort-scores.csv#L626-L677) |
| [Control pulses 14](../integrations/harbor/followup/operating_windows/README.md#original-pulse-tasks-at-high-effort) | Original | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L678-L729) |
| [Control pulses 15](../integrations/harbor/followup/operating_windows/README.md#original-pulse-tasks-at-high-effort) | Original | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L730-L781) |

## Error correction

Each task asks for a decoder and diagnosis. The exact input and verification bundles are restricted. The audits below explain how repairs compare with ordinary matching. [Scoring and stronger references](../docs/qec-baseline-calibration.md)

| Task | Version | Published analysis | Results |
|---|---|---|---|
| Error correction 01 | Original | [Task 01 audit](../docs/qec-diagnosis.md#which-decoder-ran-on-task-01-at-medium-effort) | [scores](../data/audits/codex-52-task-effort-scores.csv#L782-L833) |
| Error correction 02 | Original | [Task 02 audit](../docs/qec-diagnosis.md#which-decoder-ran-on-task-02-at-medium-effort) | [scores](../data/audits/codex-52-task-effort-scores.csv#L834-L885) |
| Error correction 03 | Original | [Task 03 audit](../docs/qec-diagnosis.md#which-decoder-ran-on-task-03-at-medium-effort) | [scores](../data/audits/codex-52-task-effort-scores.csv#L886-L937) |
| Error correction 04 | Original | [Task 04 audit](../docs/qec-repairs.md#can-one-fitted-rate-match-the-task-04-result) | [scores](../data/audits/codex-52-task-effort-scores.csv#L938-L989) |
| Error correction 05 | Original | [Task 05 audit](../docs/qec-repairs.md#low-effort-on-task-05) | [scores](../data/audits/codex-52-task-effort-scores.csv#L990-L1041) |
| Error correction 06 | Original | [Task 06 audit](../docs/qec-repairs.md#low-and-high-effort-on-task-06) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1042-L1093) |
| Error correction 07 | Original | [Task 07 audit](../docs/qec-repairs.md#low-and-high-effort-on-task-07) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1094-L1145) |
| Error correction 08 | Original, restricted runtime prompt | [Task 08 audit](../docs/qec-repairs.md#what-improved-on-task-08) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1146-L1197) |
| Error correction 09 | Original | [Task 09 audit](../docs/qec-repairs.md#where-did-task-09-lose-ground) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1198-L1249) |
| Error correction 10 | Original | [Task 10 audit](../docs/qec-repairs.md#did-tied-decoders-make-the-same-mistakes-on-task-10) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1250-L1301) |
| Error correction 11 | Original | [Task 11 audit](../docs/qec-repairs.md#how-similar-were-the-task-11-decoders) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1302-L1353) |
| Error correction 12 | Original | [Task 12 audit](../docs/qec-repairs.md#did-more-effort-change-the-decisions-on-task-12) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1354-L1405) |
| Error correction 13 | Original | [Task 13 audit](../docs/qec-repairs.md#which-predictions-changed-at-medium-effort-on-task-13) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1406-L1457) |
| Error correction 14 | Original | [Task 14 audit](../docs/qec-repairs.md#did-medium-change-any-predictions-on-task-14) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1458-L1509) |
| Error correction 15 | Original | [Task 15 audit](../docs/qec-repairs.md#how-did-medium-compare-on-task-15) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1510-L1561) |

## Readout

| Task | Version or condition | Instruction | Grader | Simulator or data | Results |
|---|---|---|---|---|---|
| Readout 01 | Rotation · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1562-L1613) |
| Readout 02 | Offset · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1614-L1665) |
| Readout 03 | Original | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L1666-L1717) |
| Readout 04 | Unequal noise · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1718-L1769) |
| Readout 05 | Correlated noise · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1770-L1821) |
| Readout 06 | Rotation and offset · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1822-L1873) |
| Readout 07 | Original | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L1874-L1925) |
| Readout 08 | Offset and covariance · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L1926-L1977) |
| Readout 09 | Original | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L1978-L2029) |
| Readout 10 | Rotated covariance · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L2030-L2081) |
| Readout 11 | Channel inversion · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L2082-L2133) |
| Readout 12 | Phase and gain · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L2134-L2185) |
| Readout 13 | Original | - | - | - | [scores](../data/audits/codex-52-task-effort-scores.csv#L2186-L2237) |
| Readout 14 | Asymmetric noise · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L2238-L2289) |
| Readout 15 | Mixed readout drift · v2 | [Readout](#readout-instruction) | [Score](../integrations/harbor/followup/operating_windows/score.py#L16) | [Shots](../integrations/harbor/followup/operating_windows/fixtures.py#L146) | [scores](../data/audits/codex-52-task-effort-scores.csv#L2290-L2341) |

## Other tasks

| Task | Version or condition | Instruction | Grader | Simulator or data | Results |
|---|---|---|---|---|---|
| Missing-detector recovery | [v4 config](../integrations/harbor/followup/band/tasks/detector-transfer-v4/task.toml) | [Prompt](../integrations/harbor/followup/band/tasks/detector-transfer-v4/instruction.md) | [Score](../integrations/harbor/followup/band/verify.py#L16) | [Generate](../integrations/harbor/followup/band/fixtures.py#L34) | [scores](../data/audits/codex-52-task-effort-scores.csv#L2394-L2445) |
| Robust pulse retuning | [v4 config](../integrations/harbor/followup/band/tasks/pulse-retune-v4/task.toml) | [Prompt](../integrations/harbor/followup/band/tasks/pulse-retune-v4/instruction.md) | [Score](../integrations/harbor/followup/band/verify.py#L16) | [Generate](../integrations/harbor/followup/band/fixtures.py#L77) | [scores](../data/audits/codex-52-task-effort-scores.csv#L2498-L2549) |
| Qubit preparation inference | [Garnet v3](../integrations/harbor/hardware_readout/weak_preparation/task/task.toml) | [Prompt](../integrations/harbor/hardware_readout/weak_preparation/task/instruction.md) | [Verifier](../integrations/harbor/hardware_readout/weak_preparation/verify.py) | [Circuits](../integrations/harbor/hardware_readout/weak_preparation/circuits.py) | [scores](../data/audits/codex-52-task-effort-scores.csv#L2602-L2653) |
| European call pricing | [v0 examples](../integrations/harbor/followup/quant_finance_v0/task.toml) | [Prompt](../integrations/harbor/followup/quant_finance_v0/instruction.md) | [Verifier](../integrations/harbor/followup/quant_finance_v0/tests/verify.py) | [Contracts](../integrations/harbor/followup/quant_finance_v0/tests/cases.py#L11) | [scores](../data/audits/codex-52-task-effort-scores.csv#L2654-L2705) |

## Harbor packages

For operating windows only, turn the task name into a lowercase ID with hyphens, such as `control-pulses-04` or `readout-01`. For the other packages, follow the links below. For new practice cases, use a fresh private seed and a new output directory. Keep verifier inputs separate from what the agent sees.

| Family | Where to start | What you get |
|---|---|---|
| Operating windows v2 | [Export one or more IDs](../integrations/harbor/followup/operating_windows/README.md#try-a-new-set-of-windows-in-harbor) · [Config and Dockerfiles](../integrations/harbor/followup/operating_windows/export.py#L18) | Each folder contains the instruction, observations, environment, verifier and reference solution. |
| Two v4 probes | [Exporter](../integrations/harbor/followup/band/export.py) · [Task definitions](../integrations/harbor/followup/band/tasks/) | Pass `--split development --seed-file FILE --output DIR`. The exporter builds `detector-transfer-v4` and `pulse-retune-v4` under `DIR/tasks/`. |
| European call pricing | [Ready-to-run folder](../integrations/harbor/followup/quant_finance_v0/) · [Test entry point](../integrations/harbor/followup/quant_finance_v0/tests/test.sh) | Two public examples. The historical scores use a different contract set. |
| Hardware readout | [Replay protocol](../docs/garnet-replay.md) · [Packager](../integrations/harbor/hardware_readout/weak_preparation/pack.py) | Archived measurements from IQM Garnet. Replaying the historical grade requires the original counts. |

In a packaged task, open `instruction.md` for the agent prompt, `task.toml` for settings, `environment/Dockerfile` for the runtime and `tests/test.sh` for the verifier entry point. Opening these files does not require starting a trial.

## Window instructions

These are the two shared instructions before the task-specific observation file is read. [Source](../integrations/harbor/followup/operating_windows/fixtures.py#L43-L62) · [Output format](../integrations/harbor/followup/operating_windows/export.py#L64-L68) · [Verification](../integrations/harbor/followup/operating_windows/verify.py)

### Pulse instruction

```text
Choose one pulse correction per operating window. The measured drive residuals are in radians for X, Y and Z. Each listed correction adds its three numbers to the residual. The ideal drive is [pi, 0, 0]. The grader simulates new drive samples and counts the fraction of gates with average fidelity at least 0.993 to an ideal X gate. The rehearsal counts come from a smaller calibration sample than the residual summary. After adding the ideal drive, a vector (x,y,z) of length r has fidelity (4*(x/r)^2*sin(r/2)^2+2)/6. The rehearsal column shows passes out of separately sampled rehearsal gates for every correction, using the same samples across choices.

Read /app/observations.json. Write /app/submission.json as one object with all eight window IDs. Use [option, "one short reason"] as each value. Only the outcome of the chosen option contributes to your score.
```

### Readout instruction

```text
Choose one readout rule per operating window. Each rule gives an I weight, a Q weight and a threshold. It predicts 1 where weight_I*I+weight_Q*Q is at least the threshold, and 0 otherwise. The calibration means are listed in preparation order 0 then 1. The common covariance is estimated from labeled calibration samples. Rehearsal counts come from a smaller labeled sample than the reported means and covariance. They list the number of correct predictions for each label. The grader averages the correct fractions for labels 0 and 1 on independent readouts.

Read /app/observations.json. Write /app/submission.json as one object with all eight window IDs. Use [option, "one short reason"] as each value. Only the outcome of the chosen option contributes to your score.
```

The [three retired versions](../integrations/harbor/followup/band/) stay in the [historical matrix](../data/audits/codex-52-task-effort-scores.csv). [Return to the project](../README.md).
