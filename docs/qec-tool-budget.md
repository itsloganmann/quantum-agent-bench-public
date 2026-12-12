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

## A separate exclusion

GPT-6.3 Astra Ultra on Error Correction 12 launched a helper. The parent record does not account for the helper's actions. The combined budget cannot be verified, so the [current matrix](../data/audits/codex-52-task-effort-scores.csv) marks this attempt unscored and leaves its score blank. It is outside all 277 grades above.

## Equal totals and equal decisions on Task 12

Five earlier submissions made 353 errors each. Their predictions agreed on every one of 300,000 shots and matched those of a correlated matcher supplied with the true noise regime. These were GPT-6.1 Terra High, GPT-6.2 Astra Low, High and Xhigh, and GPT-6.3 Astra High. This is one observed pattern. Knowing the regime did not make that matching algorithm optimal.

The only archived submission below that total, GPT-6.2 Sol Xhigh, corrected 186 of those errors and introduced 56. Its resulting 223 errors give a 77.45% reduction from ordinary matching's 989 errors, versus 64.31% for the tied submissions. In temporary copies of the Sol decoder, state-specific matching alone made 354 errors. Adding the three-way vote reduced this to 334. Restoring the final step for ambiguous cases corrected 153 errors and introduced 42, returning to 223. The full replay matched every original prediction.

We chose these examples after seeing the scores. This isolates the combined final step on these inputs only. It does not establish a hardware improvement or performance on a new sample.
