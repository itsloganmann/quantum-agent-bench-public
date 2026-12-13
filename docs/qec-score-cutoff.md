# When does a score mean fewer decoding errors?

[Error correction studies](qec-baseline-calibration.md) · [Counts by task](../data/audits/qec-score-cutoff-6f8fb4e.csv)

**A score of 28.91% beat the stronger reference on Task 04. A score of 64.55% fell short on Task 14.** Both submissions came from GPT-6.3 Astra at High effort. We chose this pair to illustrate how the comparison can reverse. Each row uses the same 300,000 simulated shots for the submission and both comparisons on that task.

| Task | Ordinary matching errors | Submission errors | Score | Stronger reference errors | Errors saved against that reference |
|---|---:|---:|---:|---:|---:|
| 04 | 4,870 | 3,462 | 28.91% | 3,631 | +169 |
| 14 | 852 | 302 | 64.55% | 298 | −4 |

The score measures the fraction of errors removed relative to ordinary matching, with a floor of zero. On Task 04 the submission removed 1,408 of 4,870 errors. The stronger reference removed 1,239. On Task 14 the submission removed 550 of 852 errors, while the stronger reference removed 554.

The [reference comparison](qec-baselines.md#retrospective-comparison-with-the-best-available-reference) uses the lowest error count from the archived non-oracle methods available on each task. Fitted pairwise matching set that count on Task 04 and offline adaptive matching set it on Task 14. Methods differ in what they observe. We selected the reference using the grading outcomes, so these margins describe the archive. They do not predict the effect of a live decoder change.

## How often would one cutoff give the wrong answer?

For each graded submission, ask whether it made **strictly fewer** errors than that task’s reference. Predict yes for scores at or above a common cutoff. We tried every distinct cutoff after seeing the answers, including predicting yes for everyone or no for everyone. We counted a missed win and an incorrect prediction of a win equally.

Of the 300 grades, 138 beat the reference, one tied and 161 lost. Even the best common cutoff made **82 mistakes**. It missed all 19 wins on Task 04 and incorrectly called 11 results wins on Task 14.

| Grades included | Grades | Actual wins | Wins missed | Ties or losses called wins | Smallest total mistakes |
|---|---:|---:|---:|---:|---:|
| All 15 tasks | 300 | 138 | 33 | 49 | 82 |
| Changed noise, Tasks 04–15 | 238 | 123 | 31 | 26 | 57 |
| Changed noise excluding restricted Task 08 | 217 | 107 | 31 | 26 | 57 |
| Seven models with High grades on every task | 105 | 47 | 8 | 23 | 31 |

We optimized the cutoff separately for each row. The rows overlap. Each grade counts once within a row, so a task with more submissions contributes more. The last row gives every task and model the same weight. These are descriptive counts on reused shots. No independence assumption or estimate of future accuracy is needed for the counting result.

For a particular task, compare the two error counts directly. If the goal is to assess diagnosis or compliance as well, [check those requirements separately](qec-diagnosis.md). The published scores and grading rules are unchanged.

## Reproduce the counts

1. Use the [frozen score matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/6f8fb4e1f33744609bea3700e296ae4624178e72/data/audits/codex-52-task-effort-scores.csv). Filter to `environment = error-correction` and `state = verified`. Keep numerical zeros. The 470 missing settings and ten unscored attempts have no numerical grade.
2. Join by task to the [reference counts](https://github.com/itsloganmann/quantum-agent-bench-public/blob/6f8fb4e1f33744609bea3700e296ae4624178e72/data/audits/qec-headroom-by-condition-c5b0cf3.csv). Use only `ordinary_errors` and `best_archived_non_oracle_errors` from that earlier table. Its submission totals refer to an older set of grades.
3. For positive scores, round `ordinary_errors × (1 − score_0_to_1)` to the nearest integer. The stored precision recovers the count on these rows. A zero score means at least as many errors as ordinary matching, which suffices to classify a loss here. The exact error count at zero cannot be recovered from the score alone.
4. Mark a win only if the count is below the stronger reference. Sort scores from highest to lowest. Begin with every win missed and zero false wins. Add each group of equal scores together, subtracting its wins from misses and adding its other rows to false wins. Keep the smallest sum. For the last row, select High model IDs with 15 verified tasks before scanning.
5. For the [per-task breakdown](../data/audits/qec-score-cutoff-6f8fb4e.csv), use the all-task cutoff at GPT-6.3 Astra Low’s Task 06 score, 208/447 before rounding. Use the stored score of that row when working from the matrix. Scanning stored decimals and scanning unrounded score fractions give the same minimum counts. The cutoff was selected in hindsight and has no role in grading.
