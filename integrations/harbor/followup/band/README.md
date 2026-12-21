# Calibration and decoder probes

All five versions are archived for future rankings. The [exporter](export.py) supports
`--split development` for two practice tasks. All nine recorded High settings tied
at displayed precision on each of these tasks, at 65.99% and 66.69% respectively.
See the [frozen inventory](../../../../scripts/competition_scope.py).

- [Missing-detector recovery](tasks/detector-transfer-v4/instruction.md)
- [Robust pulse retuning](tasks/pulse-retune-v4/instruction.md)

Three versions allowed shortcuts. A policy could rank pulse searches without probes,
select the first migration schedule or choose the middle readout threshold without
calibration. We retired these versions. The [original exporter](https://github.com/itsloganmann/quantum-agent-bench-public/tree/d557b1a6e95cd99de7193b47b47ab53e55ca9bda/integrations/harbor/followup/band)
remains available for historical replay.

## Historical five-task results

The following tables and score files describe the original five tasks.

GPT-6.2 Astra and GPT-6.2 Sol each ran one high-effort rollout per task on fresh simulator cases. Both models scored within 60–70% on all five tasks.

| Task | GPT-6.2 Astra | GPT-6.2 Sol | Best outcome on those cases |
| --- | ---: | ---: | ---: |
| [Budgeted pulse search](https://github.com/itsloganmann/quantum-agent-bench-public/blob/d557b1a6e95cd99de7193b47b47ab53e55ca9bda/integrations/harbor/followup/band/tasks/pulse-budget-v4/instruction.md) | 66.8% | 66.8% | 66.8% |
| [Missing-detector recovery](tasks/detector-transfer-v4/instruction.md) | 66.0% | 66.0% | 66.0% |
| [Readout threshold calibration](https://github.com/itsloganmann/quantum-agent-bench-public/blob/d557b1a6e95cd99de7193b47b47ab53e55ca9bda/integrations/harbor/followup/band/tasks/readout-window-v3/instruction.md) | 66.8% | 66.8% | 67.1% |
| [Robust pulse retuning](tasks/pulse-retune-v4/instruction.md) | 66.7% | 66.7% | 66.7% |
| [Post-quantum migration rehearsal](https://github.com/itsloganmann/quantum-agent-bench-public/blob/d557b1a6e95cd99de7193b47b47ab53e55ca9bda/integrations/harbor/followup/band/tasks/pqc-migration-v5/instruction.md) | 66.6% | 66.6% | 66.6% |

The scores measure independent outcomes. They include the probability a valid search meets its budget, balanced classification of missing detector events and qubit states, the rate of acceptable pulse fidelity, and the readiness rate for compatible fictional migration schedules. The best-outcome column shows the best available choices on the realized test data. This quantifies loss from uncertainty and operating conditions even when a model chooses the best option. The panel made the same selections or tied in total reward on these five tasks.

Both models achieved the best observed score on four tasks. On readout, the threshold choices lost 0.22 percentage points relative to the best observed thresholds. The [failure analysis](failure-analysis.json) reports the loss that remains under the best observed action and the extra loss from each submitted action.

All 192 checks with lost credit were linked to decisions in the final responses. Harbor 0.27.0 reproduced the reference and empty-submission checks for all five tasks with zero infrastructure errors. [Verified scores](results.json)

## Which choices changed with effort?

GPT-6.3 Astra made the same 96 choices at Medium and High effort across five simulated tasks. Both reached the best observed score on four of the five tasks. On readout threshold calibration, a different threshold in seven of 16 cases would have lifted the score from 66.84% to 67.06% on those draws.

Each row compares one GPT-6.3 Astra submission per effort with identical inputs and the same grader. The score measures weighted test outcomes. In Budgeted pulse search, the chosen search must finish within 100 ms and pass at least 55 of 64 probes. Even the strongest available choice can miss those targets.

| Simulated task | Version | Medium | High | Same choices | Best in hindsight |
| --- | --- | ---: | ---: | ---: | ---: |
| Budgeted pulse search | pulse-budget-v4 | 66.81% | 66.81% | 16/16 | 66.81% |
| Missing-detector recovery | detector-transfer-v4 | 65.99% | 65.99% | 32/32 | 65.99% |
| Post-quantum migration | pqc-migration-v5 | 66.58% | 66.58% | 16/16 | 66.58% |
| Readout threshold calibration | readout-window-v3 | 66.84% | 66.84% | 16/16 | 67.06% |
| Robust pulse retuning | pulse-retune-v4 | 66.69% | 66.69% | 16/16 | 66.69% |

The hindsight column selects the best observed option in each case after seeing the test data. The missing-detector row counts eight output choices for each of four cases. These choices share a prompt. We compared the recorded choices directly and checked ties at full grader precision because the [score matrix](../../../../data/audits/codex-52-task-effort-scores.csv) stores some historical values rounded to nine decimal places.

Matching choices do not identify how the model reached them. One submission per effort cannot establish a typical effect of changing reasoning effort.

## Eight-model comparison

All 40 high-effort rollouts were graded on the same five task versions and held-out cases. The six added models used the ChatGPT subscription. Each task score is the percentage of outcome credit awarded by its rubric.

| Codex model | Budgeted pulse search | Missing-detector recovery | Readout threshold calibration | Robust pulse retuning | Post-quantum migration |
| --- | ---: | ---: | ---: | ---: | ---: |
| `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6.1-sol`, `gpt-6-astra`, `gpt-6-sol`, `gpt-6-luna` | 66.81% | 65.99% | 66.84% | 66.69% | 66.58% |
| `gpt-5.6-luna` | 66.81% | 65.99% | 66.84% | 66.69% | 62.29% |

The grades distinguish one migration result in this cohort. The best available choices on the realized cases earned about 66–67% of outcome credit.

## Matched medium effort

GPT-6.2 Astra and GPT-6.2 Sol each completed the same five showcase tasks at medium effort on the ChatGPT subscription. Each medium-effort result exactly matched its high-effort score in the table above. The ten new grades replayed with the same held-out inputs and graders. Both models also scored 65.75% at medium and high effort on the [original Garnet acquisition](../../../../docs/garnet-replay.md#eight-models-on-the-original-acquisition).

GPT-6.1 Terra and GPT-6.1 Sol each completed the same five showcase tasks at medium effort. All ten grades replayed and exactly matched the high-effort scores in the table. Both models also scored 65.75% on the original Garnet measurements using the same prompt and grader. Each setting uses one rollout per model and task.

## GPT-6.1 Terra and Sol at extra-high effort

All ten extra-high showcase grades matched the medium- and high-effort scores in the table on the same held-out cases. The two models also scored 65.75% balanced accuracy on the [archived Garnet measurements](../../../../docs/garnet-replay.md#eight-models-on-the-original-acquisition). All 12 grades independently replayed. Each model made one submission per task. The Garnet scores use the original calibration and grading acquisitions.

## GPT-6.1 Terra and Sol at ultra effort

All 12 ultra-effort grades independently replayed on the same five showcase tasks and original archived Garnet readout. Both models matched their medium, high and extra-high results on every task. Each model made one submission per task.

## GPT-6.1 Terra and Sol at max effort

All ten max-effort showcase grades independently replayed and matched the table above on the same five task versions, held-out cases, and graders. Both models scored 66.81%, 65.99%, 66.84%, 66.69%, and 66.58%, in table order. Each model made one submission per task. All 192 checks that lost credit were linked to the final submitted decisions. Both max-effort attempts on the [archived Garnet measurements](../../../../docs/garnet-replay.md#eight-models-on-the-original-acquisition) were unscored.

## Matched low effort

All ten low-effort showcase grades replayed on the same held-out inputs and graders. Both models matched their medium- and high-effort scores on all five tasks. On the separate original Garnet acquisition, both models again scored 65.75%.

## All six reasoning settings

At extra-high, max and ultra effort, all 30 showcase grades replayed on the same inputs and scorers as high effort. Both models again matched their earlier scores. Including the two separate original Garnet grades per effort, all 36 additional grades matched. Each model used one rollout per task and effort.
