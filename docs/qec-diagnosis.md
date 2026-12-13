# Diagnosis, repair and fallback decoders

[All decoder studies](qec-baseline-calibration.md) · [Tool limits](qec-tool-budget.md)

## How often did two models diagnose and improve?

We asked whether the **same submission** passed all five grading checks, matched the simulator’s report fields exactly and made fewer logical errors than the strongest archived non-oracle reference for its task. We checked model adequacy, scope, mechanism, stationarity and the exact affected sites for local and moving faults. We required at most 40 recorded tool starts and a completion for each start. A failed command can have a completion record. The [original audit](qec-tool-budget.md#can-one-submission-both-diagnose-and-improve) explains the checks. Of 296 grades, 18 exceeded the start limit and another 30 lacked complete records. The published grades remain intact.

| Model and effort selection | Grades | Eligible | Qualifying submissions | Tasks with ≥1 qualifying model | Tasks with ≥2 qualifying models |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nine model IDs, all available efforts | 296 | 248 | 102 | 15/15 | 15/15 |
| High only, seven model IDs graded on all tasks | 105 | 96 | 39 | 13/15 | 9/15 |
| High only, four model IDs eligible on all tasks | 60 | 60 | 21 | 8/15 | 7/15 |

Each model counts once per task in the last two columns. The rows overlap. The seven-model comparison includes GPT-6 Astra and Sol, GPT-6.1 Sol and Terra, GPT-6.2 Astra and Sol, and GPT-6.3 Astra. The four-model comparison retains GPT-6 Sol, GPT-6.1 Terra, GPT-6.2 Astra and GPT-6.3 Astra.

Task 13 illustrates why pooling efforts changes coverage. GPT-6.2 Astra at Extra-high and GPT-6.3 Astra at Low made 1,175 and 1,176 errors respectively against 1,313 for the reference. Both qualified. No submission qualified on Task 13 or Task 02 in the seven-model High comparison. Pooling efforts gives a model more opportunities to qualify. These are observed results on shared simulated shots with a retrospectively selected comparator. They do not establish independent replication or show that an accurate report caused a better repair.

### Do two models qualify at the same effort?

**Nine of 15 tasks had two qualifying models at a common effort level.** Pooling all efforts gives 15 of 15. For example, the two qualifying submissions on Task 13 used different effort levels. Each of the nine tasks with a common effort had two qualifiers at High. Searching the other five levels added no further tasks.

This follow-up uses the [same 296 frozen grades](https://github.com/itsloganmann/quantum-agent-bench-public/blob/6ecabd8ba18e4ef77e6c1efa36206f4bf90948a7/data/audits/codex-52-task-effort-scores.csv). For each task and effort we counted model IDs with complete records within the tool budget. To qualify, one submission had to pass the five checks, diagnose the simulated condition exactly and make fewer logical errors than the strongest archived reference without oracle access. Unlike the seven-model panel above, each row below includes every available model at that effort, even if other tasks have missing grades.

| Effort | Grades | Eligible | Qualifying | Tasks with at least two eligible models | Of those, tasks with at least two qualifying models |
| --- | ---: | ---: | ---: | ---: | ---: |
| Low | 44 | 36 | 19 | 14 | 5 |
| Medium | 34 | 27 | 13 | 10 | 4 |
| High | 130 | 119 | 39 | 15 | 9 |
| Extra-high | 29 | 20 | 15 | 6 | 4 |
| Max | 29 | 25 | 9 | 11 | 3 |
| Ultra | 30 | 21 | 7 | 8 | 1 |

**How to check.** In the [90-row table](../data/audits/qec-same-effort-6ecabd8.csv), keep rows with at least two qualifying models and count distinct tasks. They are 01, 04–10 and 12. Requiring two different qualifying error counts gives the same nine. Requiring both models to prevent at least ten net errors each removes Task 12, leaving eight. Ten errors is a descriptive sensitivity check, not a statistical threshold.

Task 01 is an unchanged control. Task 08 used the restricted prompt. Models shared 300,000 simulated grading shots within each task. Effort labels do not equalize compute or time across models. Coverage varies, and these comparisons cannot show that changing the effort caused a better repair.

## Which decoder ran on Task 03 at Medium effort?

GPT-6.3 Astra correctly reported unchanged noise and passed all five checks. The **68.64%** score measures the reduction in logical errors relative to ordinary matching. This stationary control tests decoder choice without an injected change.

| Decoder on the same 300,000 grading shots | Errors | Errors fixed by Medium | Errors introduced by Medium |
| --- | ---: | ---: | ---: |
| Ordinary nominal matching | 169 | 137 | 21 |
| Nominal correlated matching | 53 | 0 | 0 |
| Fitted pairwise matching | 52 | 6 | 7 |
| GPT-6.3 Astra Medium | 53 | | |

Low, Medium and High agreed with nominal correlated matching on every replayed shot. The one-error deficit against the fitted decoder came from 13 disagreements.

**What ran where?** The agent observed two errors on 20,000 validation shots with its compiled search available. The grader replay made four on those same validation shots. In a temporary copy we raised a distinct exception only when the decoder found ambiguous shots and could not load the search engine. Both validation and grading replays reached that branch. The unmodified replay used the correlated fallback and reproduced the official grade. The agent’s separate timing test repeated visible inputs. Neither that test nor its separate nominal simulation measures how the compiled search would score on the frozen grading set.

## Low effort on the unchanged Task 03

GPT-6.3 Astra correctly reported no change and passed all five checks. Its compiled search made one error on the 20,000 simulated validation shots during development. The same submission made four errors on those shots in the grading environment. A diagnostic copy that raised a distinct error when the compiled library was unavailable confirmed that the grader reached the fallback. Only the unmodified submission contributed a grade.

On 300,000 frozen simulated grading shots, Low, High and nominal correlated matching agreed on every prediction. Each made 53 errors. Low corrected 137 and introduced 21 relative to ordinary matching (169 errors), a **68.64%** error reduction. Against the pairwise decoder fitted on unlabeled deployment data (52 errors), Low corrected six and introduced seven. The one-error difference on this sample gives no evidence of an improvement over that reference.

## Which decoder ran on Task 02 at Medium effort?

GPT-6.3 Astra correctly reported that the simulated noise was unchanged. It passed all five checks. Its score of **62.79%** measures the reduction in logical errors relative to ordinary matching on this one task.

| Decoder on the same 300,000 grading shots | Errors | Errors fixed by Medium | Errors introduced by Medium |
| --- | ---: | ---: | ---: |
| Ordinary nominal matching | 172 | 133 | 25 |
| Nominal correlated matching | 64 | 0 | 0 |
| Fitted pairwise matching | 63 | 7 | 8 |
| GPT-6.3 Astra Medium | 64 | | |

Low, Medium and High agreed with nominal correlated matching on every replayed shot. The one-error difference against fitted pairwise matching hides 15 disagreements. This task tests behavior under stable conditions. It supplies no evidence of recovery from a change.

**Validation and grading used different execution conditions.** The agent logged three errors on 20,000 validation shots in its own environment. Replaying that submission on the same validation shots inside the grader produced four errors, matching the correlated fallback. A temporary copy raised a distinct exception only when ambiguous shots were present and the compiled search was unavailable. Both validation and grading replays reached that branch. The unmodified replay reproduced the official grade. We have no separate grade for the compiled search. Only Medium adds a grade here.

## Low effort on the unchanged Task 02

GPT-6.3 Astra correctly reported no change and passed all five checks. Its Low-effort submission used a compiled likelihood search when available and nominal correlated matching otherwise. In development both methods made four errors on 20,000 simulated validation shots, but disagreed on four predictions. The model also generated a separate 300,000-shot simulation. Neither development sample determined the grade.

To identify the path used during grading, we made an isolated copy that raised a distinct error on entry to the fallback. The grader returned that error. On the 300,000 frozen simulated grading shots, the unmodified Low submission, High and nominal correlated matching agreed on every prediction. Each made 64 errors. Low corrected 133 errors and introduced 25 relative to ordinary nominal matching (172 errors), a **62.79%** reduction. Against the pairwise decoder fitted on unlabeled deployment data (63 errors), Low corrected seven and introduced eight. The one-error difference describes this sample only.

## Which decoder ran on Task 01 at Medium effort?

GPT-6.3 Astra correctly reported that the simulated noise was unchanged. Its program included a compiled search and a fallback to nominal correlated matching. The two paths gave different results on the **same 20,000 validation shots**.

| Evaluation | Errors | Shots |
| --- | ---: | ---: |
| Validation, compiled search available in the agent’s log | 37 | 20,000 |
| Validation, unchanged submission replayed in the grader | 47 | 20,000 |
| Grading, submitted decoder | 749 | 300,000 |
| Grading, ordinary nominal matching | 1,004 | 300,000 |
| Grading, nominal correlated matching | 749 | 300,000 |
| Grading, fitted pairwise matching | 734 | 300,000 |

We tested a temporary copy that raised a distinct error only when the compiled search was unavailable and the entire batch would use the fallback. Both the validation and grading replays reached that branch. Unmodified replays reproduced every nominal correlated prediction on both sets. The compiled validation count comes from the original run log. Its performance on the hidden grading shots is unknown.

Medium passed all five checks and scored **25.40%**. Against ordinary matching it fixed 480 errors and introduced 225. Against fitted pairwise matching it fixed 53 and introduced 68. Low, Medium and High made identical predictions in replay on all 300,000 grading shots. These results measure decoder performance under unchanged noise. Only Medium adds a new grade.

## Low effort on the unchanged Task 01

GPT-6.3 Astra correctly reported no change and passed all five checks. Its Low-effort decoder had two paths. In the model’s development environment the decoder made 36 errors on 20,000 validation shots. Replaying the same inputs under the grader gave 47 errors, exactly matching nominal correlated decoding. To test which path ran, we made a copy that stopped with a unique error if it reached the fallback. The grader produced that error on the frozen test inputs. We kept the original submission and grade.

On the same 300,000 simulated grading shots, Low, High and nominal correlated matching agreed on every prediction. Each made 749 errors. Against ordinary nominal matching (1,004 errors), Low corrected 480 and introduced 225, a **25.40%** reduction in errors. Against the stronger pairwise decoder fitted on the unlabeled deployment sample (734 errors), Low corrected 53 and introduced 68. The model avoided a false alarm, but the submitted decoder made 15 more errors than that reference.

## Low and High effort on Error Correction 12

GPT-6.3 Astra at Low and High effort produced identical predictions on all 300,000 original simulated grading shots. Each made 353 logical errors and passed all five checks. The Low submission used 28 recorded tool calls with 28 completion records. The two programs earned the same 64.31% reduction against ordinary matching’s 989 errors.

Adaptive correlated matching made 361 errors. On the same shots, each submission corrected 25 of those errors and introduced 17. This eight-error margin describes one shared sample. It provides no independent replication or evidence that changing effort improves performance. The separate [Ultra attempt](qec-tool-budget.md#a-separate-exclusion) remains unscored.
