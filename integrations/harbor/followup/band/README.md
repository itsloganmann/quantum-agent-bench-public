# Showcase tasks calibrated to 60–70%

GPT-6.2 Astra and GPT-6.2 Sol each ran one high-effort rollout per task on fresh simulator cases. Both models scored within 60–70% on all five tasks.

| Task | GPT-6.2 Astra | GPT-6.2 Sol | Best outcome on those cases |
| --- | ---: | ---: | ---: |
| [Budgeted pulse search](tasks/pulse-budget-v4/instruction.md) | 66.8% | 66.8% | 66.8% |
| [Missing-detector recovery](tasks/detector-transfer-v4/instruction.md) | 66.0% | 66.0% | 66.0% |
| [Readout threshold calibration](tasks/readout-window-v3/instruction.md) | 66.8% | 66.8% | 67.1% |
| [Robust pulse retuning](tasks/pulse-retune-v4/instruction.md) | 66.7% | 66.7% | 66.7% |
| [Post-quantum migration rehearsal](tasks/pqc-migration-v5/instruction.md) | 66.6% | 66.6% | 66.6% |

The scores measure independent outcomes. They include the probability a valid search meets its budget, balanced classification of missing detector events and qubit states, the rate of acceptable pulse fidelity, and the readiness rate for compatible fictional migration schedules. The best-outcome column shows the best available choices on the realized test data. This quantifies loss from uncertainty and operating conditions even when a model chooses the best option. The panel made the same selections or tied in total reward on these five tasks.

Both models achieved the best observed score on four tasks. On readout, the threshold choices lost 0.22 percentage points relative to the best observed thresholds. The [failure analysis](failure-analysis.json) reports the loss that remains under the best observed action and the extra loss from each submitted action.

All 192 checks with lost credit were linked to decisions in the final responses. Harbor 0.27.0 reproduced the reference and empty-submission checks for all five tasks with zero infrastructure errors. [Verified scores](results.json)

## Which choices changed with effort?

On Budgeted pulse search v4, GPT-6.3 Astra made the same 16 choices at Medium and High effort. Both scored 66.81%. Even with the test outcomes in hand, changing any choice could not have raised that score.

Each row compares one GPT-6.3 Astra submission per effort with identical inputs and the same grader. The score measures weighted test outcomes. For example, a pulse search can miss its deadline or performance target even when the chosen option succeeds most often. The hindsight column selects the best observed option in each case after seeing the test data.

| Simulated task | Version | Medium | High | Same choices | Best in hindsight |
| --- | --- | ---: | ---: | ---: | ---: |
| Budgeted pulse search | pulse-budget-v4 | 66.81% | 66.81% | 16/16 | 66.81% |

Matching choices do not identify how the model reached them. Decisions within one submission share a prompt. These comparisons cannot establish a typical effect of changing reasoning effort.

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

Run the [export script](export.py) with a new private 32-byte hexadecimal seed and a split name. The agent container sees a calibration observation file. The independent outcomes stay inside the verifier container. The generator uses NumPy and Stim. Subsequent rollouts on new simulator cases have their own score receipts. [Earlier showcase versions](../README.md)
