# How the tool limit affects the error-correction results

The original simulations asked for at most 40 tool calls. The runner counted starts and stopped a process **after it saw start 41**. It graded the files left on disk. This affects 18 of the 277 numerical error-correction results in the [December 12 snapshot](https://github.com/itsloganmann/quantum-agent-bench-public/tree/1af890e599d307884a5300801cd8da3eb01be3e8). The original grades remain available. A grade verifies a submission against the frozen grader. It does not certify that the submission stayed within 40 calls.

## Does this change the baseline comparison?

**All 15 tasks still have at least one submission that beats the strongest archived non-oracle reference** after dropping the 18 runs. This remains true under a stricter check that also requires a matching completion record for every counted start. Each comparison uses the same 300,000 simulated grading shots for the candidate and its reference within a task.

| Which submissions count | Grades | Beat ordinary matching | Beat nominal correlated matching | Fewer errors than strongest reference | Tied | More errors |
|---|---:|---:|---:|---:|---:|---:|
| All archived grades | 277 | 257 | 186 | 126 | 1 | 150 |
| At most 40 recorded starts | 259 | 240 | 174 | 117 | 1 | 141 |
| At most 40 starts and all completion records present | 229 | 211 | 150 | 98 | 1 | 130 |

We reconciled the runner's records with the original output streams. Counted events were command executions and file changes. Of the 18 final commands, ten had a successful completion record, one had a failure record and seven had no completion record. A late command could have changed the files. This audit cannot reconstruct a score at exactly 40 calls. Among the other 259 runs, 30 lacked at least one completion record despite a normal end to the turn. An absent completion record is not evidence of an extra call.

The [reference selection](qec-baseline-calibration.md#baseline-comparison-on-the-current-qec-versions) is retrospective and varies by task. The counts describe these submissions. They give more weight to tasks with more grades. They are neither independent replications nor estimates of the effect of an extra call.

## Can one submission both diagnose and improve?

**Yes on each of the 15 tasks, with a different submission allowed for each task.** We checked whether the same run passed all five grading checks, reported the simulator's condition exactly and made fewer logical errors than the strongest archived non-oracle reference on that task. Among the 229 grades with at most 40 recorded tool starts and a completion record for every start, 98 beat the reference. Of those, 96 passed all five checks and 93 also matched the stricter report criteria.

We used the [fixed 277-grade snapshot](https://github.com/itsloganmann/quantum-agent-bench-public/blob/f22ef6097cd6f3ecacbdb9f499a3f16a75417c8d/data/audits/codex-52-task-effort-scores.csv). A completion record can include a failed command. The stricter report check requires the correct adequacy decision, scope, stationarity and mechanism, plus the exact affected-qubit set for local and moving faults. The original grader allows partial localization and scores the decoder separately. These extra checks leave every grade unchanged.

| Simulated condition | Complete records within budget | Exact report and all five passes | Also beat the reference |
| --- | ---: | ---: | ---: |
| Unchanged controls, 01–03 | 47 | 40 | 8 |
| Changed conditions, 04–15 | 182 | 103 | 85 |
| Total | 229 | 143 | 93 |

On the controls, improvement means better decoding under unchanged conditions. The correct report says that the nominal model remains adequate. On changed conditions, 18 of 103 submissions with an exact report and all five passes still failed to beat the stronger reference.

### Coverage by task

Each task uses the same 300,000 simulated grading shots for every submission on that task. The reference is fitted pairwise correlated matching for Tasks 01–05 and adaptive correlated matching for Tasks 06–15. We selected these references retrospectively from the [archived methods](qec-baseline-calibration.md#headroom-by-current-qec-task). Task 08 uses the accepted restricted-runtime prompt.

| Task | Complete records within budget | Meet all three criteria | Distinct qualifying models | Qualifying High settings |
| --- | ---: | ---: | ---: | ---: |
| 01 | 17 | 2 | 2 | 2 |
| 02 | 14 | 4 | 2 | 0 |
| 03 | 16 | 2 | 2 | 1 |
| 04 | 18 | 16 | 6 | 6 |
| 05 | 16 | 13 | 6 | 6 |
| 06 | 14 | 11 | 4 | 4 |
| 07 | 11 | 7 | 5 | 5 |
| 08 | 18 | 12 | 4 | 4 |
| 09 | 16 | 3 | 3 | 2 |
| 10 | 14 | 8 | 4 | 3 |
| 11 | 14 | 2 | 2 | 1 |
| 12 | 14 | 5 | 4 | 3 |
| 13 | 16 | 1 | 1 | 0 |
| 14 | 15 | 3 | 2 | 1 |
| 15 | 16 | 4 | 3 | 1 |

**Task 13 depends on one result.** [GPT-6.2 Astra at Xhigh](qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-13) made 1,175 errors against 1,313 for adaptive matching. GPT-6.1 Sol at High also beat that reference and passed all five checks, but its reported qubit set was only a partial match. Fourteen tasks have qualifying submissions from at least two models.

At High effort alone, 39 of 119 eligible records qualified, covering 13 tasks. Tasks 02 and 13 needed another effort level for coverage in this sample. Models have unequal coverage. No single model and effort combination qualified on more than eight tasks. This retrospective check shows where the benchmark can distinguish improvements. It cannot establish how often an agent will succeed on a new sample. Reproduction of the report and event checks requires the private archives.

## Settings with a 41st start

Use the task number, model and effort together to filter the [frozen matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/1af890e599d307884a5300801cd8da3eb01be3e8/data/audits/codex-52-task-effort-scores.csv). All listed tasks are in error correction.

| Task | Model | Effort |
|---|---|---|
| 01 | GPT-6.2 Sol | Xhigh |
| 02 | GPT-6.2 Sol | Max |
| 03 | GPT-6.2 Sol | Xhigh |
| 06 | GPT-6 Astra | High |
| 06 | GPT-6.1 Sol | High |
| 07 | GPT-6.2 Sol | Max |
| 07 | GPT-6.2 Sol | Xhigh |
| 09 | GPT-6.2 Astra | Max |
| 10 | GPT-6.1 Sol | High |
| 11 | GPT-5.6 Luna | High |
| 11 | GPT-6.2 Sol | Low |
| 11 | GPT-6.2 Sol | Xhigh |
| 12 | GPT-6.2 Sol | Medium |
| 12 | GPT-6.2 Sol | Ultra |
| 13 | GPT-6.2 Sol | Xhigh |
| 14 | GPT-6.2 Astra | Xhigh |
| 14 | GPT-6.2 Sol | High |
| 15 | GPT-6.2 Sol | Xhigh |

## Matched High-effort comparisons

For the seven models with High grades on every error-correction task, removing Tasks 06, 10 and 14 for **every** model leaves 12 shared tasks. On these, 37 of 84 submissions beat the strongest archived non-oracle reference, one tied and 46 did worse. The full seven-model comparison was 47, one and 57 out of 105.

Across the entire benchmark, the original eight models share 47 High tasks. All nine share 42. Tasks 06, 10 and 11 in error correction are the affected tasks common to each of those two panels. Task 14 was already outside both. Removing the same three tasks for each model gives the following mean rubric scores.

| Model | Original eight, 47 tasks | Same eight, 44 tasks | All nine, 42 tasks | Same nine, 39 tasks |
|---|---:|---:|---:|---:|
| GPT-6.3 Astra | Outside panel | Outside panel | 63.61% | 64.59% |
| GPT-6.2 Sol | 62.79% | 63.98% | 63.70% | 65.11% |
| GPT-6.2 Astra | 61.31% | 62.61% | 62.07% | 63.59% |
| GPT-6.1 Terra | 53.38% | 53.58% | 56.51% | 56.97% |
| GPT-6.1 Sol | 59.58% | 61.33% | 61.13% | 63.21% |
| GPT-6 Sol | 49.69% | 51.18% | 51.54% | 53.37% |
| GPT-6 Luna | 39.78% | 42.49% | 42.95% | 46.26% |
| GPT-6 Astra | 62.04% | 63.93% | 63.31% | 65.53% |
| GPT-5.6 Luna | 41.38% | 44.21% | 43.12% | 46.44% |

The nine-model ordering changes. GPT-6.2 Sol leads on 42 tasks and GPT-6 Astra leads on 39. Both the task mix and denominator change, so this does not establish a better model under equal compute. The filter covers observed QEC starts only. It does not certify tool use on other environments.

## How sensitive is the High ranking to the task set?

Omitting Error Correction 11 alone switches the highest mean from GPT-6.2 Sol to GPT-6 Astra. On that task, the two scores were 71.28% and 32.80%. On the other 41 tasks, the means were 63.52% and 64.05%. We checked every single omission. GPT-6.2 Sol led in 36 of the 42 comparisons. GPT-6.3 Astra and GPT-6 Astra each led in three.

The [December 12 matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/f62b5a183f5e138150e6931c93c8a2497ad5e213/data/audits/codex-52-task-effort-scores.csv) contains 458 numeric High grades and ten unscored attempts. We retained the 42 task versions with a numeric score for all nine models, including earned zeros. The [task list and omission results](../data/audits/high-task-inclusion-f62b5a1.csv) identify which tasks enter each mean.

| Model | All 42 shared tasks | 39 within the QEC call limit | 36 with complete QEC records | Times first after one omission from 42 |
|---|---:|---:|---:|---:|
| GPT-6.2 Sol | 63.70% | 65.11% | 67.12% | 36 |
| GPT-6.3 Astra | 63.61% | 64.59% | 66.86% | 3 |
| GPT-6 Astra | 63.31% | 65.53% | 67.49% | 3 |
| GPT-6.2 Astra | 62.07% | 63.59% | 65.68% | 0 |
| GPT-6.1 Sol | 61.13% | 63.21% | 64.70% | 0 |
| GPT-6.1 Terra | 56.51% | 56.97% | 58.62% | 0 |
| GPT-6 Sol | 51.54% | 53.37% | 56.99% | 0 |
| GPT-5.6 Luna | 43.12% | 46.44% | 49.78% | 0 |
| GPT-6 Luna | 42.95% | 46.26% | 50.11% | 0 |

The 42 tasks include ten simulated error-correction tasks. We checked the recorded tool starts and completions for all 90 of those submissions. Four submissions exceeded 40 starts, across Tasks 06, 10 and 11. Removing those tasks for every model gives the 39-task comparison. On Tasks 02, 04 and 13, at least one model stayed within the limit but had a start without a matching completion. Removing these tasks too leaves 36, including four error-correction tasks. These filters apply only to QEC tool records. The same 32 other tasks stay in all three columns.

To reproduce the table, join the task list to the pinned matrix by task, version, prompt revision and environment. Select verified High rows and average each model's unrounded scores equally over the tasks marked 1 in the chosen column. For the last column, leave out one shared task at a time and rank the nine new means. The comparisons overlap. They measure sensitivity to task selection. They do not estimate the effect of enforcing a tool limit on the same problem. The raw tool records remain private.

## A separate exclusion

GPT-6.3 Astra Ultra on Error Correction 12 launched a helper. The parent record does not account for the helper's actions. The combined budget cannot be verified, so the [current matrix](../data/audits/codex-52-task-effort-scores.csv) marks this attempt unscored and leaves its score blank. It is outside all 277 grades above.

## Equal totals and equal decisions on Task 12

Five earlier submissions made 353 errors each. Their predictions agreed on every one of 300,000 shots and matched those of a correlated matcher supplied with the true noise regime. These were GPT-6.1 Terra High, GPT-6.2 Astra Low, High and Xhigh, and GPT-6.3 Astra High. This is one observed pattern. Knowing the regime did not make that matching algorithm optimal.

The only archived submission below that total, GPT-6.2 Sol Xhigh, corrected 186 of those errors and introduced 56. Its resulting 223 errors give a 77.45% reduction from ordinary matching's 989 errors, versus 64.31% for the tied submissions. In temporary copies of the Sol decoder, state-specific matching alone made 354 errors. Adding the three-way vote reduced this to 334. Restoring the final step for ambiguous cases corrected 153 errors and introduced 42, returning to 223. The full replay matched every original prediction.

We chose these examples after seeing the scores. This isolates the combined final step on these inputs only. It does not establish a hardware improvement or performance on a new sample.
