# Baseline strength and model selection

[All decoder studies](qec-baseline-calibration.md) · [Tool limits](qec-tool-budget.md)

## Retrospective comparison with the best available reference

For each task, we took the lowest observed error count among nominal correlated matching, the pairwise-correlation decoder, the stale decoder, and the offline adaptive decoder when available. Within each task, the submissions and reference decoders used the same held-out shots. Across 138 archived high-effort grades, 42 had fewer logical errors, one tied, and 95 had more. At least one submission improved on this comparison on 14 of 15 tasks. These values describe the frozen samples and select the comparison retrospectively.

On four of the ten tasks with an adaptive decoder, its error count fell within ten of true-regime correlated matching on the same 300,000 shots per task. The true-regime decoder has privileged information and represents one reference method. The observed count differences can guide fresh qualification of a revised task.

In the completed prediction replay of these ten comparisons, true-regime matching made fewer errors on eight tasks and more on two. The largest observed gaps were 2,636 fewer errors on task 07 and 855 fewer on task 09. Both are retrospective observations on one frozen sample per task and motivated the fresh comparison below.

### Can switching between two decoders explain the gains?

**On Task 11, even perfect switching would leave 341 logical errors. GPT-6.2 Sol at High made 253.** That submission must have corrected at least 88 shots that both reference decoders missed.

We compared two fixed sets of predictions on the same 300,000 simulated shots per task. One came from the offline adaptive decoder. The other came from correlated matching given the simulator’s true noise regime. Imagine seeing the correct answer on every shot and picking whichever of these two predictions is right. This deliberately unrealistic rule fails only where both are wrong.

On Task 11 the adaptive decoder made 366 errors. True-regime matching corrected 25 of those and introduced 27 elsewhere, for 368 errors. The two missed the same 341 shots (366 − 25 or 368 − 27). Ordinary matching made 881 errors, so even the perfect choice between the two would score only 100 × (1 − 341/881) = 61.29%.

| Task | Errors both missed | Best score from switching | Submissions with fewer errors | Of those, also qualifying |
| --- | ---: | ---: | ---: | ---: |
| 06 | 1,561 | 50.11% | 3 / 21 | 1 |
| 07 | 5,305 | 67.23% | 0 / 18 | 0 |
| 08 | 1,453 | 59.54% | 9 / 21 | 9 |
| 09 | 1,924 | 66.45% | 0 / 20 | 0 |
| 10 | 1,332 | 51.10% | 1 / 20 | 0 |
| 11 | 341 | 61.29% | 2 / 21 | 2 |
| 12 | 336 | 66.03% | 1 / 19 | 1 |
| 13 | 981 | 50.25% | 0 / 20 | 0 |
| 14 | 276 | 67.61% | 2 / 19 | 2 |
| 15 | 281 | 63.12% | 1 / 19 | 1 |

The 302-grade snapshot included 198 submissions on these ten tasks. Nineteen beat the switching limit and 16 also met the [grading, exact diagnosis and tool requirements](qec-diagnosis.md#how-often-did-two-models-diagnose-and-improve). Nine of those 16 came from three model IDs on Task 08, which used a restricted runtime. The other nine tasks contributed seven qualifying submissions out of 177 graded.

None of the ten switching limits reached 70%. Four submissions reached that score, all from GPT-6.2 Sol on Tasks 11, 12 and 14. A single fixed algorithm could also correct shared mistakes. These counts give a lower bound on how many shared mistakes each submission corrected. They cannot identify its method or predict performance on a new sample.

**How to check.** In the [paired counts](../data/audits/qec-selector-limits-302.csv), subtract `fixed` from `adaptive` or `introduced` from `true_regime` to get `joint_errors`. This table uses the [302-grade matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/c26841c3a9f173fe03d0eb4f1f36d7f6c1310fe4/data/audits/codex-52-task-effort-scores.csv). The four subsequent Medium submissions also exceeded their switching limits. Task 12 had 353 errors against a limit of 336. Task 13 had 1,173 against 981. Task 14 had 303 against 276. Task 15 had 435 against 281. For each verified row on Tasks 06 through 15, compare its unrounded score with `1 − joint_errors / ordinary`. Count only scores strictly above that fraction. The published decimal precision resolves every comparison here. The qualification column also uses archived reports and tool records. Models and effort levels reuse the same shots within a task. The analysis leaves all grades unchanged.

## Matched baseline audit across reasoning efforts

We applied the same comparison to the archived Extra-high and the verified Max grades through both Task 14 results on the original task versions. Each task uses 300,000 frozen simulated grading shots. Attempts without a numeric grade are outside these counts.

| Reasoning effort | Grades | Fewer logical errors | Same count | More logical errors |
| --- | ---: | ---: | ---: | ---: |
| High | 138 | 42 | 1 | 95 |
| Extra-high | 27 | 17 | 0 | 10 |
| Max | 25 | 11 | 0 | 14 |
| Total | 190 | 70 | 1 | 119 |

Across the three efforts, all 15 original tasks had at least one submitted decoder that beat the strongest available archived non-oracle reference. The 25 verified Max grades cover thirteen tasks, with a win on seven. These are descriptive comparisons on the original shots. The benchmark grade and its required checks are scored separately, and the fresh-draw results below have their own denominators.

## Baseline comparison on the current QEC versions

The [December 14 score matrix snapshot](https://github.com/itsloganmann/quantum-agent-bench-public/blob/7e7f60113f6901c4677e0045bbdcd347b81dbd3f/data/audits/codex-52-task-effort-scores.csv) contains 306 verified QEC grades across 15 task versions. The later Extra High results on [Task 01](qec-diagnosis.md#extra-high-effort-on-the-unchanged-task-01), [Task 02](qec-diagnosis.md#extra-high-effort-on-the-unchanged-task-02), [Task 03](qec-diagnosis.md#extra-high-effort-on-the-unchanged-task-03), [Task 04](qec-repairs.md#can-one-fitted-rate-match-the-task-04-result), [Task 05](qec-repairs.md#task-05-across-four-effort-settings), [Task 06](qec-repairs.md#high-and-extra-high-on-task-06), [Task 07](qec-repairs.md#extra-high-effort-on-task-07), [Task 08](qec-repairs.md#extra-high-effort-on-task-08), [Task 09](qec-repairs.md#extra-high-effort-on-task-09), [Task 10](qec-repairs.md#extra-high-effort-on-task-10), [Task 11](qec-repairs.md#extra-high-effort-on-task-11) and [Task 12](qec-repairs.md#did-more-effort-change-the-decisions-on-task-12) bring the matrix to 318 QEC grades, with 452 settings without a grade and 10 unscored attempts. For each of the 306 grades in the snapshot, we compared the submitted decoder with three references on the same 300,000 frozen simulated shots. Each row below describes the same 306 submissions.

| Comparison decoder | Submission made fewer errors | Same error count | Submission made more errors |
| --- | ---: | ---: | ---: |
| Ordinary nominal matching (the grading reference) | 286 | 9 | 11 |
| Nominal correlated matching | 207 | 40 | 59 |
| Strongest archived non-oracle reference for the task | 141 | 1 | 164 |

We compared the predictions behind every equal error count. The nine submissions tied with ordinary matching and the 40 tied with nominal correlated matching reproduced their respective reference predictions on every shot. Of the 40 correlated ties, 38 came from the three stationary controls (16 on Task 01, ten on Task 02 and twelve on Task 03). These checks use retained submissions. For the earlier GPT-6.2 Astra submission on Task 03 at Medium effort, the archived write history corroborates the retained decoder, but the original source digest is unavailable.

The strongest archived reference had one tie. That submission changed 18 predictions, as detailed below. The tables by effort and task use the strongest archived reference.

| Prompt version and effort | Grades | Fewer logical errors | Same count | More logical errors |
| --- | ---: | ---: | ---: | ---: |
| Original, Low | 41 | 21 | 0 | 20 |
| Original, Medium | 41 | 22 | 0 | 19 |
| Original, High | 121 | 42 | 1 | 78 |
| Original, Extra-high | 27 | 17 | 0 | 10 |
| Original, Max | 27 | 11 | 0 | 16 |
| Original, Ultra | 28 | 12 | 0 | 16 |
| Task 08 restricted runtime, Low | 3 | 3 | 0 | 0 |
| Task 08 restricted runtime, Medium | 3 | 3 | 0 | 0 |
| Task 08 restricted runtime, High | 9 | 5 | 0 | 4 |
| Task 08 restricted runtime, Extra-high | 2 | 2 | 0 | 0 |
| Task 08 restricted runtime, Max | 2 | 2 | 0 | 0 |
| Task 08 restricted runtime, Ultra | 2 | 1 | 0 | 1 |
| Total | 306 | 141 | 1 | 164 |

All 14 original-prompt tasks and the accepted restricted-runtime task 08 had at least one submission with fewer errors than its comparison decoder. Of the 141 observed wins, 127 prevented at least ten net errors. GPT-6.2 Astra and GPT-6.2 Sol accounted for 93 wins across their 177 verified grades. Other models showed improvement on task 01, where those two models made more errors than the comparison decoder in all eleven of their verified settings.

At the [7e7f601 snapshot](https://github.com/itsloganmann/quantum-agent-bench-public/blob/7e7f60113f6901c4677e0045bbdcd347b81dbd3f/data/audits/codex-52-task-effort-scores.csv), the 780 QEC settings comprised 306 verified grades, 464 settings without a grade and 10 unscored attempts. An earlier 277-grade [joint check of reports, repairs and tool records](qec-tool-budget.md#can-one-submission-both-diagnose-and-improve) found qualifying submissions on all 15 tasks. The strongest available decoder was selected retrospectively on the same frozen sample, and different model settings on a task share those shots. These comparisons measure observed headroom under the frozen conditions. The benchmark grade uses the task rubric and the ordinary nominal matching baseline.

The sole equal-count comparison was GPT-6 Astra at High effort on original task 03. Both the submitted decoder and the fitted pairwise-correlated reference made **52 logical errors on the same 300,000 simulated shots**. The archived submission's weighted matching ensemble changed 18 predictions, fixing nine errors and introducing nine. It made 117 fewer errors than ordinary nominal matching and one fewer than nominal correlated matching. The paired replay uses the original grade and adds the count of differing predictions.

### Headroom by current QEC task

Each row uses a consistent reference across the task's model settings. The reference is the lowest archived error count among nominal correlated matching, fitted pairwise matching, stale correlated matching, and adaptive correlated matching, where available. GPT-6.2 Astra and Sol's signed High-effort counts show the reference errors minus the submission errors. Positive values mean the submission made fewer errors on the same 300,000 simulated shots.

| Task | Graded | Fewer errors | Same count | More errors | Largest reduction | Astra High | Sol High |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 | 20 | 2 | 0 | 18 | 164 | -15 | -15 |
| 02 | 21 | 8 | 0 | 13 | 25 | -1 | +12 |
| 03 | 21 | 5 | 1 | 15 | 27 | -1 | -1 |
| 04 | 21 | 19 | 0 | 2 | 705 | +169 | +169 |
| 05 | 21 | 18 | 0 | 3 | 453 | +210 | +210 |
| 06 | 21 | 18 | 0 | 3 | 300 | +47 | +46 |
| 07 | 18 | 17 | 0 | 1 | 3,051 | +2,625 | +1,595 |
| 08 (restricted runtime) | 21 | 16 | 0 | 5 | 847 | +839 | +788 |
| 09 | 20 | 4 | 0 | 16 | 211 | -356 | -402 |
| 10 | 20 | 11 | 0 | 9 | 328 | +54 | -751 |
| 11 | 21 | 2 | 0 | 19 | 113 | -230 | +113 |
| 12 | 20 | 9 | 0 | 11 | 138 | +8 | -197 |
| 13 | 21 | 5 | 0 | 16 | 205 | -192 | -189 |
| 14 | 20 | 3 | 0 | 17 | 84 | -203 | -6 |
| 15 | 20 | 4 | 0 | 16 | 46 | -104 | -74 |

For the restricted-runtime Task 08, adaptive correlated matching made 2,092 errors. Earlier Max and Ultra margin comparisons used the 1,834-error windowed method, which was given the simulator's candidate noise circuits and inferred the active regime. The table uses the adaptive reference for all Task 08 settings. On that reference, Astra Max prevented 846 net errors, Sol Max prevented 363, Astra Ultra prevented 840, and Sol Ultra made 190 more errors. The windowed results remain available as a separate comparison with extra information.

The [Task 09 comparison across three effort levels](qec-repairs.md#can-three-effort-levels-close-the-gap-on-task-09) adds one grade to the earlier 299. Medium beat both nominal references and trailed the adaptive decoder. The [Task 10 Medium result](qec-baseline-calibration.md#where-did-the-tied-decoders-differ-on-task-10) brought the total to 301. It beat all three references. The [Task 11 Medium result](qec-repairs.md#how-similar-were-the-task-11-decoders) brought the total to 302. It tied High on every prediction and made three more errors than adaptive matching. The [Task 12 Medium result](qec-repairs.md#did-more-effort-change-the-decisions-on-task-12) brought the total to 303. It matched Low and High on every shot and made eight fewer errors than adaptive matching. The [Task 13 Medium result](qec-repairs.md#which-predictions-changed-at-medium-effort-on-task-13) brought the total to 304. It made 140 fewer errors than adaptive matching and three fewer than Low. The [Task 14 Medium result](qec-repairs.md#did-medium-change-any-predictions-on-task-14) brought the total to 305. Medium matched Low on every shot and made five more errors than adaptive matching. The [Task 15 Medium result](qec-repairs.md#how-did-medium-compare-on-task-15) brings the total to 306. It made 126 more errors than adaptive matching. The snapshot analyses below retain their original denominators.

### Can an unchanged decoder pass after a fault?

On all **12 changed conditions**, nominal correlated matching made fewer errors than ordinary matching even though it kept the pre-change noise model. It failed the numerical repair checks on **all 12**. It cleared them on all three unchanged controls. The same choice of decoder can therefore improve the numerical score without adapting to the fault.

For example, on Task 09, ordinary matching made 5,735 logical errors in 300,000 simulated shots. Accounting for correlations with the original noise model reduced that count to 4,610, a 19.62% reduction. The unchanged decoder still failed the repair checks. Refitting the pairwise model reduced the count to 3,557 and cleared both numerical checks. Offline adaptive matching made 3,394 errors. For these decoder comparisons we assume a correct diagnosis and test only the two numerical requirements. The reference decoders did not submit reports.

In the [299-grade snapshot](https://github.com/itsloganmann/quantum-agent-bench-public/blob/6b4afd5d844de802b1c07f9b246fc0fb397a76c6/data/audits/codex-52-task-effort-scores.csv), we compared the full five checks with a separate question. Did the submitted decoder make strictly fewer errors than the best archived non-oracle reference on the same task?

| Condition | Grades | Passed all five checks | Passed and beat reference | Passed without beating reference | Beat reference but failed a check |
| --- | ---: | ---: | ---: | ---: | ---: |
| Unchanged (01–03) | 62 | 54 | 15 | 39 | 0 |
| Changed (04–15) | 237 | 143 | 119 | 24 | 4 |
| All tasks | 299 | 197 | 134 | 63 | 4 |

All 24 passing submissions in the changed group that fell short of the reference made more errors. Of the four that beat it but failed a check, three lacked a report and one gave an incorrect diagnosis. Of the 39 passing submissions on unchanged controls that did not beat the reference, 38 made more errors and one tied.

**How to check.** Sum the [per-task counts](../data/audits/qec-repair-checks-6b4afd5.csv) by condition. The column `pass_without_win` includes `pass_tie`. For the numerical comparison, `nominal_correlated_reduction` is ordinary errors minus nominal correlated errors. The fitted reference cleared the numerical checks on four of 12 changed tasks. The adaptive reference cleared them on all ten where available. The [ordinary and correlated counts](../data/audits/qec-headroom-by-condition-c5b0cf3.csv), [fitted and adaptive counts](../data/audits/qec-reference-inputs-15fde47.csv) and [frozen matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/6b4afd5d844de802b1c07f9b246fc0fb397a76c6/data/audits/codex-52-task-effort-scores.csv) support the count comparisons. We checked the five outcomes against retained grading records. The scores alone cannot recover the reports.

These are all numerical grades in that snapshot, including the [tool-budget exceptions](qec-tool-budget.md). Task 08 uses its restricted runtime. Within a task, submissions share a simulated sample. The strongest reference was selected retrospectively and methods have different inputs. The counts describe these submissions and do not estimate independent replication or real-time performance.

### When does the reference change the answer?

On **Task 14**, GPT-6.2 Sol at Medium effort made **304 logical errors** in 300,000 simulated shots. It passed all five checks and reported the simulated condition exactly. It prevented 168 errors on net compared with fitted pairwise matching (472 errors), yet made six more errors than the adaptive decoder (298). The submission and shots stayed fixed.

The two references use different information. Fitted pairwise matching estimates error rates from unlabeled deployment observations and updates the nominal error model. The offline adaptive decoder uses the pre-change circuit and the task seed to simulate detector rates under candidate faults. It looks at earlier and later detector outcomes around each shot. The same task seed also enters the simulator’s construction of the noise process and the grading sample seed. The decoder receives no explicit fault list, per-shot regime labels or held-out logical labels. This shared information rules out treating the reference as blind to the simulator design. The comparison cannot isolate the benefit of a particular algorithm or establish how either would perform in real time.

We checked all **195 graded submissions** on the ten simulations with both references in the [fixed score matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/15fde470caa9da5b886010333ada467e6ccf2fc7/data/audits/codex-52-task-effort-scores.csv). Each submission used the same 300,000 simulated shots as its references within a task. A win requires strictly fewer errors. **44 submissions beat the fitted decoder and lost to the adaptive decoder.** None switched in the other direction or tied either reference. The references do not change the official score, which uses ordinary matching.

| Task | Fitted errors | Adaptive errors | Grades | Beat fitted | Beat adaptive | Beat fitted only |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 06 | 1,871 | 1,717 | 21 | 18 | 18 | 0 |
| 07 | 15,632 | 9,394 | 18 | 17 | 17 | 0 |
| 08 | 2,489 | 2,092 | 21 | 17 | 16 | 1 |
| 09 | 3,557 | 3,394 | 19 | 6 | 4 | 2 |
| 10 | 2,280 | 1,474 | 19 | 16 | 10 | 6 |
| 11 | 538 | 366 | 20 | 13 | 2 | 11 |
| 12 | 579 | 361 | 19 | 17 | 8 | 9 |
| 13 | 1,428 | 1,313 | 20 | 4 | 4 | 0 |
| 14 | 472 | 298 | 19 | 15 | 3 | 12 |
| 15 | 404 | 309 | 19 | 7 | 4 | 3 |
| **Total** | | | **195** | **130** | **86** | **44** |

**Label correction.** The earlier Task 06 and 07 comparisons called the 1,717 and 9,394 error references fitted. The archived reference records identify both as offline adaptive matching (`adaptive_corr`). Fitted pairwise matching (`pij_corr`) made 1,871 and 15,632 errors respectively. The error counts, paired differences and grades are unchanged.

**Does a correct diagnosis settle the comparison?** We restricted the same sample to the 83 submissions that passed all five checks, met the [exact diagnosis criteria](qec-tool-budget.md#can-one-submission-both-diagnose-and-improve) and had a completion record for every recorded tool start within the 40-call limit. All 83 beat fitted matching. Of those, 64 beat adaptive matching and 19 lost to it. The 19 losses came from Tasks 09 (two), 11 (eight) and 14 (nine). Several submissions can share a model or make identical predictions. These counts describe the archived sample.

**Reproduction.** For each verified score on Tasks 06–15, multiply ordinary matching errors from the [reference table](../data/audits/qec-headroom-by-condition-c5b0cf3.csv) by one minus the score and round to the nearest integer. This recovers the error count for positive scores. A zero means at least as many errors as ordinary matching. Both alternatives have fewer errors than ordinary matching on these ten tasks, so zeros lose both comparisons. Compare with the [per-task reference counts and filtered totals](../data/audits/qec-reference-inputs-15fde47.csv). The score file alone cannot reproduce the diagnosis and tool-record filter. We checked that filter against retained reports and execution records. Task 08 uses its restricted runtime prompt. Tasks 01–05 do not have an archived adaptive reference.

### Which predictions changed on Task 08?

GPT-6.3 Astra at Medium effort made **1,265 logical errors** on the 300,000 frozen simulated shots and passed all five checks. Its score of **64.77%** measures the reduction from ordinary matching. All three efforts below used the same restricted-runtime prompt. The table compares Medium with each alternative on the same shots.

| Alternative | Errors in alternative | Errors Medium fixed | Errors Medium introduced | Net errors prevented by Medium |
| --- | ---: | ---: | ---: | ---: |
| Ordinary matching | 3,591 | 2,717 | 391 | +2,326 |
| Nominal correlated matching | 2,724 | 1,813 | 354 | +1,459 |
| Adaptive correlated matching | 2,092 | 1,138 | 311 | +827 |
| GPT-6.3 Astra Low | 1,269 | 96 | 92 | +4 |
| GPT-6.3 Astra High | 1,245 | 43 | 63 | −20 |

Low and Medium differed on **188 shots**. A four-error lead hides how often each decoder corrected a mistake by the other. These are single submissions on one shared sample. They cannot establish that changing effort improves accuracy. See the [separate Low and High controls](qec-repairs.md#what-improved-on-task-08) for a test of what tracking contributed.

**Grade recovery.** The model completed its turn. The controller stopped during scoring before it saved the final receipt. We reconstructed the submitted decoder and report from the trace and verified both files byte for byte. An isolated replay of the frozen grader reproduced the error count in the original predictions. A separate execution matched all 300,000 predictions, including the same 1,265 errors. The decoder uses a time limit for refinement, so other machines may stop at a different point. This entry counts one model submission.

### What changed on Task 07 at Medium effort?

On 300,000 frozen simulated shots, GPT-6.3 Astra at Medium effort made **8,714 logical errors** and passed all five grading checks. Its **46.17%** score measures the reduction from ordinary matching (16,187 errors). Against the strongest archived non-oracle reference (9,394 errors), the same submission fixed **4,197** errors and introduced **3,517**, for **680 fewer** overall.

The submitted decoder could run a compiled search or fall back to correlated matching. A diagnostic marker in an isolated copy showed that the grader caught an error during compilation or loading. Forcing the matching fallback in a second copy reproduced all 300,000 predictions. The grade belongs to the unmodified submission.

| Shots used to select the matching model for each shot | Logical errors | Errors the submitted window fixed | Errors it introduced |
| --- | ---: | ---: | ---: |
| Current shot only | 9,704 | 2,403 | 1,413 |
| Current shot and up to three earlier shots | 8,954 | 759 | 519 |
| Submitted window, up to three shots on either side of the current shot | 8,714 | 0 | 0 |

We changed only the window bounds in two diagnostic copies. Using the current shot alone put the decoder 310 errors behind the offline adaptive reference. Including preceding shots put it 440 ahead. Including subsequent shots prevented another 240 errors on balance. These retrospective checks describe one batch and add no grades. The submitted window uses future observations, so this result cannot establish live decoding performance.

The [Low and High submissions](qec-repairs.md#low-and-high-effort-on-task-07) made 6,765 and 6,767 errors respectively on the same shots. The three programs differed in more than their window choices. One submission per effort cannot isolate the effect of reasoning effort.

### Which decoder ran on Task 06 at Medium effort?

GPT-6.3 Astra correctly diagnosed the change and passed all five grading checks on original Task 06. Its Medium submission made **1,669 logical errors on 300,000 simulated shots**. The score of **46.66%** measures the reduction from ordinary nominal matching, which made 3,129 errors.

The strongest archived non-oracle reference made 1,717 errors. On those same shots, the submission corrected 155 of the reference’s errors and introduced 107, preventing 48 on balance. Compared with Astra’s High submission, Medium corrected two errors and introduced one. One submission per setting cannot establish an advantage for either effort.

The decoder included a compiled method and a matching fallback. In a separate copy, a diagnostic marker fired when the decoder caught a compilation or loading error inside the grader. Forcing the matching fallback in another copy reproduced all 300,000 predictions of the unmodified submission. The score therefore describes the fallback. Only the unmodified submission contributed a grade.

## Does one model account for the improvements?

No single model accounts for all the improvements on any of the 15 tasks. To check this, we removed one model ID at a time, including all its effort settings. For each of the nine exclusions, at least one remaining submission on every task still beat the strongest archived non-oracle reference on the same 300,000 simulated shots. Tasks 01–03 are stationary controls. The other twelve contain faults.

In the 299-grade snapshot used for this exclusion analysis, 163 submissions passed all five checks, met the strict diagnosis requirement and had complete tool records within budget. Of those, 105 made fewer logical errors than the reference for their task. We count an improvement only when all these conditions hold. The High column counts such improvements among all graded High submissions. Restricting the comparison to High leaves two tasks without one, Tasks 02 and 13.

| Task | Graded | Met checks | Improved | Model IDs with an improvement | High | Fewest net errors prevented after exclusion |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 | 20 | 17 | 2 | 2 | 2/9 | 160 |
| 02 | 21 | 14 | 4 | 2 | 0/9 | 21 |
| 03 | 21 | 15 | 2 | 2 | 1/9 | 16 |
| 04 | 21 | 18 | 18 | 6 | 6/9 | 386 |
| 05 | 21 | 16 | 15 | 6 | 6/9 | 439 |
| 06 | 21 | 13 | 13 | 4 | 4/9 | 52 |
| 07 | 18 | 9 | 9 | 5 | 5/8 | 2,629 |
| 08 | 21 | 14 | 14 | 4 | 4/9 | 846 |
| 09 | 19 | 5 | 3 | 3 | 2/8 | 188 |
| 10 | 19 | 8 | 8 | 4 | 3/9 | 49 |
| 11 | 20 | 10 | 2 | 2 | 1/9 | 53 |
| 12 | 19 | 6 | 6 | 4 | 3/8 | 8 |
| 13 | 20 | 2 | 2 | 2 | 0/9 | 137 |
| 14 | 19 | 12 | 3 | 2 | 1/8 | 9 |
| 15 | 19 | 4 | 4 | 3 | 1/8 | 4 |

For the last column, take the largest qualifying decrease in errors among the remaining submissions after each exclusion, then take the smallest of those nine decreases. Equivalently, rank each model ID by its best qualifying result and take the second entry. The remaining margin can be as little as 8 errors on Task 12, 9 on Task 14 and 4 on Task 15.

This retrospective check asks whether the recorded submissions demonstrate room to improve. Models can share ancestry, effort coverage differs and the same shots are reused. A small observed difference may reverse on a new sample. The reference methods also use different information and resources. This check does not establish independent replication or alter the grading baseline.

<details>
<summary>Recheck the exclusions by model ID</summary>

The entries are the largest qualifying decreases in logical errors for each model on that task, across all its recorded efforts. We omit model IDs with no qualifying decrease on that task. Absence from a row does not establish a tie or a loss. For any task, discard a model and take the largest remaining decrease.

| Task | Best qualifying decrease by model ID |
| --- | --- |
| 01 | `gpt-6-astra` (164), `gpt-6.1-sol` (160) |
| 02 | `gpt-6.2-astra` (25), `gpt-6.2-sol` (21) |
| 03 | `gpt-6.2-sol` (22), `gpt-6.1-sol` (16) |
| 04 | `gpt-6-astra` (705), `gpt-6.2-sol` (386), `gpt-6.1-terra` (242), `gpt-6-sol` (169), `gpt-6.2-astra` (169), `gpt-6.3-astra` (169) |
| 05 | `gpt-6-astra` (453), `gpt-6.1-sol` (439), `gpt-6.2-sol` (294), `gpt-6.2-astra` (211), `gpt-6.1-terra` (210), `gpt-6.3-astra` (210) |
| 06 | `gpt-6.2-sol` (163), `gpt-6.1-terra` (52), `gpt-6.2-astra` (48), `gpt-6.3-astra` (48) |
| 07 | `gpt-6.1-sol` (2,729), `gpt-6.3-astra` (2,629), `gpt-6.2-astra` (2,625), `gpt-6.2-sol` (1,595), `gpt-6-astra` (1,142) |
| 08 | `gpt-6.3-astra` (847), `gpt-6.2-astra` (846), `gpt-6.2-sol` (788), `gpt-6-astra` (347) |
| 09 | `gpt-6.1-sol` (211), `gpt-6.2-sol` (188), `gpt-6-astra` (75) |
| 10 | `gpt-6.2-astra` (54), `gpt-6.3-astra` (49), `gpt-6.2-sol` (44), `gpt-6.1-terra` (24) |
| 11 | `gpt-6.2-sol` (113), `gpt-6.2-astra` (53) |
| 12 | `gpt-6.2-sol` (138), `gpt-6.1-terra` (8), `gpt-6.2-astra` (8), `gpt-6.3-astra` (8) |
| 13 | `gpt-6.2-astra` (138), `gpt-6.3-astra` (137) |
| 14 | `gpt-6.2-sol` (84), `gpt-6-astra` (9) |
| 15 | `gpt-6.2-sol` (46), `gpt-6.2-astra` (4), `gpt-6.3-astra` (1) |

We used the [299 QEC grades in this snapshot](https://github.com/itsloganmann/quantum-agent-bench-public/blob/94f1e09dae91190a672a9cf9e9cf24279c7fa26c/data/audits/codex-52-task-effort-scores.csv) and retained reports and tool logs. The [strict checks](qec-tool-budget.md#can-one-submission-both-diagnose-and-improve) require a submitted diagnosis and at most 40 recorded tool starts with corresponding completions. A refused request before execution on Task 08 Medium is excluded from the start count. The public score alone cannot reconstruct those checks.

</details>

## How large were the improvements?

On every simulated fault task, at least one submission prevented **30 or more errors in 300,000 shots** compared with the strongest archived non-oracle reference. At 300 fewer errors, only Tasks 04, 05, 07 and 08 qualified. These counts use the same submissions at both cutoffs.

The size of the gain depends on the denominator. On Task 02, an unchanged control, the best qualifying submission prevented 25 of the reference's 63 errors (39.7%). On Task 10, it prevented 54 of 1,474 (3.7%). Task 10 had the larger gain per shot and the smaller reduction relative to the reference. It was the only task without a qualifying reduction of at least 5%.

| Minimum net reduction | All tasks, ≥1 ID | All tasks, ≥2 IDs | Fault tasks, ≥1 ID | Fault tasks, ≥2 IDs |
| --- | ---: | ---: | ---: | ---: |
| 1 error | 15 | 15 | 12 | 12 |
| 30 errors (1 per 10,000 shots) | 13 | 10 | 12 | 9 |
| 300 errors (1 per 1,000 shots) | 4 | 4 | 4 | 4 |
| 1% of reference errors | 15 | 15 | 12 | 12 |
| 5% of reference errors | 14 | 10 | 11 | 7 |
| 10% of reference errors | 12 | 9 | 9 | 6 |

Each cell counts tasks on which at least one or at least two distinct model IDs met the cutoff. The first three tasks are unchanged controls. We used the [300 verified QEC grades](https://github.com/itsloganmann/quantum-agent-bench-public/blob/f203e6190feae435724299a9f804b9f70429913e/data/audits/codex-52-task-effort-scores.csv). Of these, 163 passed all five checks with an exact diagnosis and complete tool records within budget. Of those, 105 beat the reference. The one additional grade since the [model exclusion analysis](#does-one-model-account-for-the-improvements) failed both repair checks, leaving the qualifying gains unchanged.

<details>
<summary>Recalculate the cutoffs from the error counts</summary>

Each model ID contributes its largest qualifying net reduction across efforts on a task. The two gain columns give the largest and second largest of those values from distinct IDs. See the [per-model counts](#does-one-model-account-for-the-improvements) and the [reference error counts](../data/audits/qec-headroom-by-condition-c5b0cf3.csv). Compare either column directly with the count cutoff, or divide it by the reference errors for a relative reduction. Include equality. All comparisons on a task use the same 300,000 simulated shots.

| Task | Reference errors | Largest gain | Second model's gain |
| --- | ---: | ---: | ---: |
| 01 | 734 | 164 | 160 |
| 02 | 63 | 25 | 21 |
| 03 | 52 | 22 | 16 |
| 04 | 3,631 | 705 | 386 |
| 05 | 2,143 | 453 | 439 |
| 06 | 1,717 | 163 | 52 |
| 07 | 9,394 | 2,729 | 2,629 |
| 08 | 2,092 | 847 | 846 |
| 09 | 3,394 | 211 | 188 |
| 10 | 1,474 | 54 | 49 |
| 11 | 366 | 113 | 53 |
| 12 | 361 | 138 | 8 |
| 13 | 1,313 | 138 | 137 |
| 14 | 298 | 84 | 9 |
| 15 | 309 | 46 | 4 |

</details>

These illustrative cutoffs describe the archived sample. We chose them after seeing earlier results. Effort coverage varies, models can share ancestry and the same shots were used to select the reference and the best submission. A cutoff alone cannot establish statistical significance, a deployment benefit or performance on fresh shots.

## What if every task gets the same six attempts?

With six submissions per task, 12 of 15 tasks had a qualifying improvement. On five tasks, both models qualified at a common effort level. We counted one submission from each of GPT-6.2 Astra and Sol at Low, High and Ultra on every task.

In the full archive, a task with more attempts has more chances to show an improvement. We selected models using coverage alone. Only GPT-6.2 Astra and Sol had grades on all 15 tasks at more than one effort. Low, High and Ultra were the three efforts with complete coverage for both. We used the [fixed score matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/35ae4d7182cbe3733d7b6367c74d7f7cf41e4c9d/data/audits/codex-52-task-effort-scores.csv) and retained all 90 grades.

All 90 submitted decoders made fewer logical errors than ordinary matching. Only 44 beat the strongest archived non-oracle reference on the same 300,000 simulated shots per task. None tied that reference. **32 of the 90 submissions qualified** after also requiring all five grading checks, a [strictly correct report and complete tool records within budget](qec-tool-budget.md#can-one-submission-both-diagnose-and-improve). This additional check leaves every original grade unchanged.

| Task | Beat stronger reference | Complete tool records within budget | Qualified | Astra efforts that qualified | Sol efforts that qualified |
| --- | ---: | ---: | ---: | --- | --- |
| 01 | 0 | 6 | 0 | None | None |
| 02 | 3 | 4 | 1 | None | Low |
| 03 | 2 | 5 | 1 | None | Ultra |
| 04 | 6 | 6 | 6 | Low, High, Ultra | Low, High, Ultra |
| 05 | 6 | 5 | 5 | Low, High | Low, High, Ultra |
| 06 | 6 | 3 | 3 | Low, High | High |
| 07 | 6 | 4 | 4 | Low, High | Low, High |
| 08 | 5 | 5 | 4 | Low, High, Ultra | High |
| 09 | 0 | 5 | 0 | None | None |
| 10 | 4 | 4 | 3 | High, Ultra | Low |
| 11 | 2 | 5 | 2 | Low | High |
| 12 | 2 | 4 | 1 | High | None |
| 13 | 0 | 4 | 0 | None | None |
| 14 | 1 | 4 | 1 | None | Ultra |
| 15 | 1 | 6 | 1 | None | Low |
| **All** | **44** | **70** | **32** | | |

Each task row covers six submissions. The first two count columns overlap. We found 70 submissions with at most 40 tool starts and a matching completion for every start. Another 17 stayed within budget but lacked at least one matching completion. Three exceeded the budget. Of the 70 with complete records within budget, 47 met the five grading checks and the stricter report criteria. Of those, 32 beat the stronger reference.

Tasks 01–03 test unchanged conditions. Two of those controls had a qualifying improvement. Among the twelve fault tasks, ten had one, including Task 08 under its restricted runtime. Both models qualified on seven fault tasks when allowed to use different efforts. Requiring a common effort left Tasks 04–08. On Task 10, for example, Astra qualified at High and Ultra while Sol qualified at Low.

On Tasks 01, 09 and 13, none of the six decoders beat the stronger reference, even before we checked their reports. The [full archive](#does-one-model-account-for-the-improvements) includes qualifying submissions on all three. One example is GPT-6.2 Astra on Task 13 at Extra-high, outside the three common efforts. It prevented 138 net errors relative to the adaptive decoder. A missing win in this panel therefore does not establish a ceiling.

**Recheck the counts.** Count a task once if either effort list contains an entry. For agreement at a common effort, check whether the two lists overlap. For the error comparison, all 90 matrix scores are positive. Multiply one minus each score by the task’s [ordinary error count](../data/audits/qec-headroom-by-condition-c5b0cf3.csv), round to the nearest integer and compare with the strongest reference count. The reference is fitted pairwise matching on Tasks 01–05 and offline adaptive matching on Tasks 06–15. The public scores alone cannot verify the report and tool checks.

This is a retrospective comparison. The models share a generation, each task reuses one sample, and the stronger reference was selected on that sample. The results describe the available submissions. They do not estimate how often a new run will improve or whether increasing effort causes an improvement.

## Does higher effort reduce logical errors?

For GPT-6.2 Astra and Sol, increasing effort from High to Ultra gave **10 reductions, 10 ties and 10 increases** in logical errors. Each comparison holds the model and task fixed. We paired the same 90 submissions from the preceding table, using the same 300,000 simulated shots within each task.

| Effort change | Fewer errors | Equal count | More errors | Gained qualification | Lost qualification | Qualified at both | Qualified at neither |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Low to High | 8 | 10 | 12 | 5 | 4 | 8 | 13 |
| High to Ultra | 10 | 10 | 10 | 2 | 8 | 5 | 15 |
| Low to Ultra | 6 | 11 | 13 | 3 | 8 | 4 | 15 |

Each row compares the two models on 15 tasks. Read the first three counts as changes in decoder errors and the last four as changes in qualification. A qualifying submission beat the strongest archived non-oracle reference, passed all five checks, gave a strictly correct report and had complete tool records within budget. Of 30 submissions at each effort, 12 qualified at Low, 13 at High and 7 at Ultra.

The High to Ultra comparison includes six unchanged controls and 24 pairs with faults. Among the fault pairs, nine improved, six tied and nine worsened. Restricted-runtime Task 08 contributed one improvement and one regression. Across all tasks, 19 pairs had complete tool records within budget at both efforts. Within those 19, four improved, eight tied and seven worsened.

[Task 07](qec-low.md#astra-at-ultra-effort-on-original-error-correction-07) illustrates why the two comparisons differ. Astra made 6,769 errors at High and 6,343 at Ultra. Both beat the adaptive reference at 9,394 errors. The Ultra log had 35 tool starts and 34 matching completions, so only High qualified under the additional record check. This leaves both published grades unchanged.

There was one submission per setting. The rows reuse submissions and the two models share a generation. Equal counts can hide different predictions. These comparisons describe this archive and do not establish that changing effort caused a difference.

## How much does one task change the result?

Across the 11 original simulated fault tasks, each of six GPT-6.2 settings made fewer errors in total than the strongest archived non-oracle references. **Omit Task 07 and all six made more.** Omitting any other single task left at least five of the six ahead.

We used the same 90 submissions as in the effort comparison above. The 11 tasks are 04–07 and 09–15. We set aside the unchanged controls (01–03) and the restricted runtime (08) for this comparison. Each task has 300,000 shots. For each task we used the strongest archived non-oracle result, fitted pairwise matching on Tasks 04–05 and offline adaptive matching on Tasks 06–07 and 09–15. Together these references made 24,400 errors across these 11 tasks, including 9,394 on Task 07 alone.

### Errors prevented on the original fault tasks

A positive number means fewer logical errors than the reference. The first numeric column counts tasks with fewer errors. The last two columns add up to the 11-task total.

| GPT-6.2 setting | Tasks won out of 11 | All 11 | Task 07 alone | Other ten |
| --- | ---: | ---: | ---: | ---: |
| Astra Low | 7 | +1,848 | +2,053 | -205 |
| Astra High | 6 | +2,028 | +2,625 | -597 |
| Astra Ultra | 5 | +2,427 | +3,051 | -624 |
| Sol Low | 6 | +435 | +912 | -477 |
| Sol High | 5 | +514 | +1,595 | -1,081 |
| Sol Ultra | 5 | +158 | +777 | -619 |

Astra Ultra won on five of the 11 tasks. It prevented 3,051 errors on Task 07 and added 624 on net across the other ten. Counting task wins and adding up errors answer different questions.

### What did the five checks catch?

Across the ten original fault tasks other than Task 07, all six GPT-6.2 settings made more errors than the reference decoders in total. **Keeping the reference whenever a submission failed a check reversed the result for all six settings.** This is a retrospective calculation. Two checks use repair outcomes on the same grading shots, and we selected the strongest reference on those shots. A practitioner would need separate validation data to make this decision before deployment.

The ten tasks are 04–06 and 09–15. The five checks cover report submission, the decision about whether the nominal model still fits, diagnosis and two repair thresholds. Each number is the reference error count minus the errors under the stated rule, summed over the ten tasks. Positive numbers mean fewer errors. Keeping the reference contributes zero on that task. The last column also requires an exact diagnosis, at most 40 tool starts and a completion record for each start.

| GPT-6.2 setting | Use every submission | Require all five checks | Also require exact diagnosis and tool records |
| --- | ---: | ---: | ---: |
| Astra Low | −205 | +519 | +461 |
| Astra High | −597 | +488 | +488 |
| Astra Ultra | −624 | +472 | +215 |
| Sol Low | −477 | +600 | +553 |
| Sol High | −1,081 | +532 | +538 |
| Sol Ultra | −619 | +464 | +463 |

All 60 submissions earned positive scores against ordinary matching. Of the 32 that passed all five checks, 28 beat the strongest archived non-oracle reference. The other four added 3 errors on Task 11, 46 on Task 12 and 18 and 6 on Task 14. All 28 that failed a check made more errors than the reference.

**The same pattern did not hold across the full archive.** We checked all 300 grades in the [frozen score matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/abe6fcd8212227b5b7b21e3983eddac34e1f9f30/data/audits/codex-52-task-effort-scores.csv) for the 15 error correction tasks, including the stationary controls and restricted Task 08. The matched group contains the same six GPT-6.2 settings per task. We then checked the 210 other graded submissions for exceptions. Both groups reuse the same shots within a task.

| Group | All five checks passed? | Grades | Fewer errors | Equal | More errors |
| --- | --- | ---: | ---: | ---: | ---: |
| Matched | Yes | 61 | 44 | 0 | 17 |
| Matched | No | 29 | 0 | 0 | 29 |
| Other | Yes | 136 | 90 | 1 | 45 |
| Other | No | 74 | 4 | 0 | 70 |

**Four decoders beat the reference despite failing a check.** Three lacked a submitted report. They prevented 2,041, 11 and 205 errors on Tasks 07, 09 and 13, respectively. A fourth prevented 741 on Task 07 but gave an incorrect diagnosis. Conversely, 62 of 197 passing submissions made more errors than the reference. A report can fail even when its decoder reduces errors. A pass certifies the stated thresholds and can still leave a stronger alternative ahead.

[Counts by task and group](../data/audits/qec-five-checks-abe6fcd.csv) · [What each check measures](#when-a-correct-diagnosis-falls-short-of-repair)

Sum the fewer, equal and more columns within each group to recover the second table. The CSV also sums reference errors minus submission errors separately for passes and failures. Each submission is one comparison. These sums can count the same shot several times. The four exceptions came from a follow-up search on archived outputs. They provide no independent estimate of future error rates.

### Does the choice of decoder change the conclusion?

**Yes.** Leave out Task 07 and compare the same submissions on the remaining ten tasks. Fitted pairwise matching made 16,903 errors. The six settings made 15,211 to 16,087. Each saved **816 to 1,692 errors** against fitted matching, yet each made **205 to 1,081 more** than the strongest archived non-oracle references. Switching the comparator changes the margin by 1,897 errors for every setting.

For example, on Task 10, Sol High made 2,225 errors. That is 55 fewer than fitted matching and 751 more than offline adaptive matching. A claim that this program improved the decoder needs to name the decoder it replaced.

The same result holds when we compare two fixed methods on the eight remaining tasks that have both references (06 and 09–15). Offline adaptive matching made 9,232 errors. Each submission set fell between that count and the 11,129 errors from fitted matching, with totals from 9,816 to 10,692.

<details>
<summary>Logical errors per 300,000 simulated shots on each task</summary>

| Task | Fitted | Strongest | Astra Low | Astra High | Astra Ultra | Sol Low | Sol High | Sol Ultra |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 04 | 3,631 | 3,631 | 3,462 | 3,462 | 3,462 | 3,462 | 3,462 | 3,462 |
| 05 | 2,143 | 2,143 | 1,933 | 1,933 | 1,933 | 1,849 | 1,933 | 1,933 |
| 06 | 1,871 | 1,717 | 1,670 | 1,670 | 1,670 | 1,670 | 1,671 | 1,670 |
| 07 | 15,632 | 9,394 | 7,341 | 6,769 | 6,343 | 8,482 | 7,799 | 8,617 |
| 09 | 3,557 | 3,394 | 3,826 | 3,750 | 3,805 | 3,815 | 3,796 | 3,742 |
| 10 | 2,280 | 1,474 | 1,424 | 1,420 | 1,425 | 1,430 | 2,225 | 1,696 |
| 11 | 538 | 366 | 313 | 596 | 369 | 528 | 253 | 581 |
| 12 | 579 | 361 | 353 | 353 | 567 | 497 | 558 | 407 |
| 13 | 1,428 | 1,313 | 1,501 | 1,505 | 1,482 | 1,461 | 1,502 | 1,515 |
| 14 | 472 | 298 | 316 | 501 | 504 | 508 | 304 | 214 |
| 15 | 404 | 309 | 413 | 413 | 413 | 263 | 383 | 405 |
| All 11 | 32,535 | 24,400 | 22,552 | 22,372 | 21,973 | 23,965 | 23,886 | 24,242 |
| Without 07 | 16,903 | 15,006 | 15,211 | 15,603 | 15,630 | 15,483 | 16,087 | 15,625 |

Fitted means pairwise matching fitted to detector correlations. Strongest uses the same fitted counts on 04 and 05 and [offline adaptive matching](../data/audits/qec-reference-inputs-15fde47.csv) on the other rows. Lower is better. Subtract a model column from the reference column to recover net errors prevented. The ten-task totals cover three million shots per setting. All six settings reuse the same shots.

</details>

We chose this check after observing the large contribution of Task 07. It describes these archived simulations. It cannot establish which method to deploy on a new fault, how many individual errors changed in each direction, or whether a diagnosis was correct.

### Mean score and error count across all 15 tasks

The picture changes when we include the three controls and Task 08. Five settings made fewer total errors than the references, and three still did after removing Task 07. The reference total across all 15 tasks was 27,341.

| GPT-6.2 setting | Mean rubric score | Total errors | Net prevented | Net prevented without 07 |
| --- | ---: | ---: | ---: | ---: |
| Astra Low | 49.95% | 24,670 | +2,671 | +618 |
| Astra High | 46.68% | 24,491 | +2,850 | +225 |
| Astra Ultra | 47.11% | 24,091 | +3,250 | +199 |
| Sol Low | 47.79% | 26,579 | +762 | -150 |
| Sol High | 47.66% | 26,043 | +1,298 | -297 |
| Sol Ultra | 46.43% | 27,363 | -22 | -799 |

Astra Low had the highest mean score. Astra Ultra made 579 fewer errors. Each rubric score here measures the fraction of ordinary matching errors removed on that task. Averaging those fractions gives each task equal weight. Summing errors gives each simulated shot equal weight. The two summaries order seven of the 15 pairs of settings differently.

**Reproduction.** Filter the [fixed score matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/dd8419bbddbed1d0679eff8fa56fce9c45769d5e/data/audits/codex-52-task-effort-scores.csv) to error correction, GPT-6.2 Astra and Sol, and Low, High and Ultra. All 90 grades are positive. Join the [reference counts](../data/audits/qec-headroom-by-condition-c5b0cf3.csv) by task. Round `ordinary_errors × (1 − score_0_to_1)` to the nearest integer. Subtract that count from `best_archived_non_oracle_errors` on each task and sum the differences within each setting. Repeat the sum leaving out one task at a time, keeping the model and effort fixed.

This retrospective comparison retains all grades, including [incomplete tool records](qec-tool-budget.md). It measures decoder errors separately from qualification. The reference was selected on each frozen sample. All settings share shots within a task, and there was one submission per setting and task. These checks do not establish how often a repair will work on new draws or which task mix a device will encounter.

## Does a choice based on earlier labels hold up?

We compared two fixed sets of simulated predictions on Tasks 06–15, the ten with an offline adaptive reference. For each task, we chose GPT-6.3 Astra High if it made strictly fewer logical errors than the adaptive decoder on the first 20,000 grading shots in stored order. We kept the adaptive decoder on a tie. We counted errors on the remaining 280,000 shots only.

**The early choice was worse on four of the nine tasks with the original runtime.** All four decisions came down to a tie or a single error. On Task 12, for instance, the decoders each made 23 errors on the first 20,000 shots. The tie rule kept the adaptive decoder, which then made 338 errors against Astra’s 330.

| Task | First 20,000, adaptive minus Astra errors | Choice | Later adaptive errors | Later Astra errors | Later errors with choice |
| --- | ---: | --- | ---: | ---: | ---: |
| 06 | +8 | Astra | 1,598 | 1,559 | 1,559 |
| 07 | +137 | Astra | 8,733 | 6,243 | 6,243 |
| 09 | −26 | Adaptive | 3,180 | 3,518 | 3,180 |
| 10 | +2 | Astra | 1,377 | 1,330 | 1,330 |
| 11 | +1 | Astra | 344 | 348 | 348 |
| 12 | 0 | Adaptive | 338 | 330 | 338 |
| 13 | −12 | Adaptive | 1,225 | 1,468 | 1,225 |
| 14 | +1 | Astra | 277 | 282 | 282 |
| 15 | −1 | Adaptive | 284 | 282 | 284 |
| **Nine tasks** | | | **17,356** | **15,360** | **14,789** |

Across those 2,520,000 later shots, choosing by the first block saved 571 errors against always using Astra and 2,567 against always using the adaptive decoder. **Task 07 accounted for 2,490 of the latter.** Excluding it leaves 77 fewer errors than adaptive and 571 fewer than Astra across eight tasks. We kept Task 08 separate because of its restricted runtime. Astra led by 55 errors in its first block and made 1,166 errors afterward, against 1,958 for adaptive.

**Limits.** We knew the full-batch totals before choosing this split. We fixed the rule before computing the two blocks. The blocks use disjoint labels, but both prediction files came from the original full batch. A decoder can use detector information across the split. The live task supplies no such grading labels for selection. This retrospective check cannot establish performance on a new acquisition or show that the choice could be made online.

[Paired counts for both blocks](../data/audits/qec-label-split-b591f1e.csv). To check each row, subtract introduced errors from fixed errors. This equals adaptive errors minus Astra errors on that block. The two blocks together recover the original 300,000-shot comparison for each task. All grades and versions are unchanged.

### Does the choice change with a different sample of labels?

**The choice of decoder changed on six of nine tasks** when we varied which 20,000 labels informed the decision. We kept the test shots fixed. On Tasks 11–15, each decoder led outright in at least one block. Task 10 switched only because of a tie. On simulated Task 13, for example, GPT-6.3 Astra High made 97 errors in the fourth block and the offline adaptive decoder made 100. The rule therefore selected Astra. On the final 200,000 shots, Astra corrected 214 of the adaptive decoder’s errors and introduced 429, leaving **215 more errors**. The other four blocks all picked the adaptive decoder.

For each task, we divided the first 100,000 grading shots in stored order into five consecutive blocks. We made a separate decision using only the labels in each block. We selected Astra only if it made fewer errors, keeping the adaptive decoder on a tie. Each row below uses the indicated block for all nine original-runtime tasks (06, 07 and 09–15). Every row scores the same final 200,000 shots per task, or 1.8 million shots overall. The pooled row uses five times as many selection labels.

| Selection labels | Tasks choosing Astra | Test errors | Errors saved vs adaptive | Errors saved vs Astra | Saved vs adaptive without Task 07 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Block 1 | 5 | 10,560 | +1,833 | +479 | +56 |
| Block 2 | 5 | 10,560 | +1,833 | +479 | +56 |
| Block 3 | 7 | 10,558 | +1,835 | +481 | +58 |
| Block 4 | 4 | 10,764 | +1,629 | +275 | −148 |
| Block 5 | 4 | 10,582 | +1,811 | +457 | +34 |
| All five pooled | 7 | 10,558 | +1,835 | +481 | +58 |

Always using the adaptive decoder gave 12,393 errors. Always using Astra gave 11,039. All five blocks picked Astra on Task 07, saving 1,777 errors on that task alone. Without Task 07, the choices ranged from **58 fewer to 148 more errors** than always using adaptive on the same 1.6 million shots. On Task 08, which had a restricted runtime and is reported separately, every block picked Astra. Astra made 838 test errors and adaptive made 1,398.

[Paired counts for every block](../data/audits/qec-selection-blocks-683bc72.csv) give the inputs to the comparison. In the CSV, a positive adaptive-minus-Astra difference favors Astra. To reproduce a column, choose a decoder from the selection rows, then sum that decoder’s error count on each task’s test row. Compare the sum with the fixed decoder on the same tasks. The best per-task choices with hindsight would total 10,545 errors across the nine tasks.

We knew the full results and the earlier 20,000-shot split before fixing this check. The five decisions reuse a common test set, and each decoder could use detector information from the entire batch. This retrospective analysis measures sensitivity to the labels used for selection. It supplies no new grades or independent deployment trials.

## How many improvements are distinguishable?

### Where the Task 06 submissions disagreed

Three submissions scored **46.66%** on Task 06. Each made 1,669 errors. On six of the 300,000 simulated shots, one decoder disagreed with the other two. All three passed the five checks and reported the simulated change exactly. Each made 1,460 fewer errors than ordinary matching (3,129) and 48 fewer than the offline adaptive reference (1,717), the strongest archived non-oracle decoder for this task.

| Submission | Fixed vs. adaptive reference | New errors vs. adaptive reference | Net prevented |
|---|---:|---:|---:|
| GPT-6.2 Astra, Extra-high | 155 | 107 | 48 |
| GPT-6.2 Astra, Max | 156 | 108 | 48 |
| GPT-6.3 Astra, Medium | 155 | 107 | 48 |

Even the two rows with **155 fixes and 107 new errors** differed on two shots. Each decoder got one of those shots right. The Max submission differed on six shots from Extra-high and four from Medium. Across all three, 298,328 predictions were unanimously right and 1,666 unanimously wrong. These are small differences on one frozen sample. They establish distinct outputs without identifying a better effort level.

### What the 298 grades establish

Of [298 graded submissions](https://github.com/itsloganmann/quantum-agent-bench-public/blob/c73425e86ef798edb266e539dd4a4920ef69ee76/data/audits/codex-52-task-effort-scores.csv), 137 reduced errors relative to the strongest archived non-oracle decoder for their task. These wins include at least **91 distinct prediction patterns**, counted within tasks and summed. The reference was selected retrospectively. The sample includes three unchanged controls, eleven changed conditions with the original prompt and one changed condition with a restricted runtime prompt (08).

| Criterion | Submissions | Distinct error totals | Minimum distinct patterns | Tasks with two models producing different qualifying patterns | At a common effort |
|---|---:|---:|---:|---:|---:|
| Fewer errors than the strongest archived reference | 137 | 89 | 91 | 15/15 | 11/15 |
| Also passes all five checks, gives an exact diagnosis and has complete tool records within budget | 104 | 66 | 68 | 15/15 | 9/15 |
| Also prevents at least ten net errors | 94 | 60 | 62 | 12/15 | 8/15 |

**How to read the table.** A task can contribute several settings of the same model. The last two columns require different model IDs. The final column also requires a common effort within each task. The comparison pools six effort levels and nine model IDs with uneven coverage. On Tasks 12, 14 and 15, only GPT-6.2 Sol met the ten-error criterion. This ten-error margin tests sensitivity to small wins. It has no effect on grades and carries no significance claim.

**Reproduction.** In the [per-task counts](../data/audits/qec-distinct-predictions-c73425e.csv), the three rows above correspond to `wins`, `joint` and `joint10`. Within each task, distinct error totals imply distinct prediction vectors. Count each winning total once, then add two on Task 06 because replay resolved the 1,669-error group into three patterns. Other ties stay grouped, so these totals are lower bounds. Patterns can differ by very few shots and do not establish independent algorithms or replications.

The [reference table](../data/audits/qec-headroom-by-condition-c5b0cf3.csv) and pinned matrix allow a check of the first row’s distinct error totals. For positive scores, round ordinary errors × (1 − score) to the nearest integer. Keep counts strictly below the best archived non-oracle count. Use the pinned matrix for coverage. The [joint checks](qec-tool-budget.md#can-one-submission-both-diagnose-and-improve) and exact ties additionally depend on private reports, execution logs and predictions. Of 250 submissions within the tool and logging limits, 104 met all joint criteria. The ten unscored attempts and 472 open settings contribute no grades.

### Earlier comparison on 284 grades

At the [284-grade snapshot](https://github.com/itsloganmann/quantum-agent-bench-public/blob/7cd896ab21a1211fffdf08f3027a9ef021c1e4c3/data/audits/codex-52-task-effort-scores.csv), **130 submissions beat the strongest archived reference, with at least 85 distinct prediction patterns across tasks**. We counted different logical-error totals within each task, then summed those counts. Two different totals on the same shots require different predictions. Identical totals can conceal different errors, so this gives a lower bound. It does not count independent trials or distinct algorithms.

| Criterion on the same submission | Settings | Distinct winning totals summed over tasks | Tasks with a win | Tasks with two models earning different winning totals |
|---|---:|---:|---:|---:|
| Fewer errors than the strongest archived non-oracle reference | 130 | 85 | 15 | 15 |
| Also passes all five checks, reports the exact condition and has a complete tool record within budget | 97 | 62 | 15 | 14 |
| Same checks and at least ten net errors prevented | 87 | 56 | 15 | 11 |

We applied the [joint check](qec-tool-budget.md#can-one-submission-both-diagnose-and-improve) to the earlier 277 grades and seven additional Low-effort grades. On Task 04, 14 of the 17 qualifying settings prevented exactly 169 errors. The other three prevented 242, 386 and 705. On Task 13 only one submission met the joint criteria. With the descriptive ten-error cutoff, Tasks 12 through 15 each have qualifying results from just one model. The cutoff does not change a grade.

To reproduce the first row, use [the task reference counts](https://github.com/itsloganmann/quantum-agent-bench-public/blob/7cd896ab21a1211fffdf08f3027a9ef021c1e4c3/data/audits/qec-headroom-by-condition-c5b0cf3.csv). For each positive QEC score, round ordinary errors × (1 − score) to the nearest integer. Retain counts below the task's strongest reference. A clipped zero cannot beat that reference. The stricter rows also require archived reports and execution records.

## Choosing a model without using the target score

How often does a model chosen on other tasks beat a strong decoder? In a retrospective check, a model chosen by its scores on the other ten tasks beat ordinary matching on **11 of 11** tasks, nominal correlated matching on **9 of 11** and the strongest archived non-oracle reference on **6 of 11**. Picking the best of the seven after seeing each task’s scores gave 11 wins. No single model won more than seven.

We used the seven models with High-effort grades on all 15 simulations in the [fixed matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/f68a06faad14532fe04f5f7d20c0435a5b570c60/data/audits/codex-52-task-effort-scores.csv). We set aside the three unchanged controls and Task 08, which has a different runtime contract. For each remaining task, we ranked the models by their unweighted mean rubric score on the other ten, retaining scored zeros and all historical grades, including runs flagged in the tool audit. No first-place ties occurred. GPT-6.3 Astra led for ten choices. GPT-6.1 Sol led when Task 10 was left out.

The table compares logical errors on the same 300,000 simulated shots within each task. Positive savings mean fewer errors than the [strongest archived reference](https://github.com/itsloganmann/quantum-agent-bench-public/blob/f68a06faad14532fe04f5f7d20c0435a5b570c60/data/audits/qec-headroom-by-condition-c5b0cf3.csv). The last column counts how many more errors the selected model made than the lowest-error model among the seven on that task.

| Task | Selected model errors | Reference errors | Errors saved | Extra errors versus best of seven |
| --- | ---: | ---: | ---: | ---: |
| 04 | 3,462 | 3,631 | +169 | 536 |
| 05 | 1,933 | 2,143 | +210 | 243 |
| 06 | 1,670 | 1,717 | +47 | 253 |
| 07 | 6,767 | 9,394 | +2,627 | 102 |
| 09 | 3,758 | 3,394 | -364 | 575 |
| 10 | 2,325 | 1,474 | -851 | 905 |
| 11 | 369 | 366 | -3 | 116 |
| 12 | 353 | 361 | +8 | 0 |
| 13 | 1,568 | 1,313 | -255 | 369 |
| 14 | 302 | 298 | -4 | 13 |
| 15 | 308 | 309 | +1 | 0 |

For example, Task 10 had 2,325 errors under the selected model versus 1,474 under the reference. Another model in the panel made 1,420. The selected submission recorded 41 tool starts and 40 completions. We retained the archived grade and flagged the [budget overrun](qec-tool-budget.md). Omitting this choice without replacing it leaves six wins in ten. All six wins had complete action records within budget, passed the five grading checks and matched the applicable diagnosis fields exactly. A one-error margin on Task 15 describes this draw only.

Keeping one model fixed across all eleven tasks gave the following win counts against the strongest reference. The last column also requires complete records within 40 starts, all five checks and an exact diagnosis.

| High-effort model | Fewer errors | Also meets all checks |
| --- | ---: | ---: |
| gpt-6-astra | 6 | 5 |
| gpt-6-sol | 2 | 1 |
| gpt-6.1-sol | 6 | 3 |
| gpt-6.1-terra | 6 | 5 |
| gpt-6.2-astra | 6 | 6 |
| gpt-6.2-sol | 5 | 5 |
| gpt-6.3-astra | 7 | 7 |

Ranking by all eleven original changed-condition tasks selected GPT-6.3 Astra for the four separate checks. It tied nominal correlated matching on each stationary control and made 15 more errors than the fitted reference on Task 01 and one more on each of Tasks 02 and 03. On restricted Task 08 it beat the strongest reference by 847 errors. These four tasks were excluded from model selection and the eleven-task comparison.

To reproduce the error comparisons, take the High rows in the linked matrix and compare each selected score to one minus the reference error count divided by ordinary matching errors. For a positive score, the error count is the nearest integer to ordinary errors × (1 − score). A clipped zero cannot identify the exact error count. No selected score was zero. The tool and report checks require private records.

This is a retrospective selection exercise on known simulations. The model choice excludes each target score, but the reference was selected on the grading sample. The tasks share simulation methods, and the rankings reuse many of the same scores. The win counts do not estimate the probability of success on a new device.

## What changes with a stronger baseline?

Six models had High-effort grades on all 15 current QEC tasks in the [matrix at a7abaf6](https://github.com/itsloganmann/quantum-agent-bench-public/blob/a7abaf68d4c5ab200ccd64de38fa2e56b3efdb95/data/audits/codex-52-task-effort-scores.csv). We kept those models fixed to compare the three references. They were GPT-6 Astra, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra and GPT-6.2 Sol. Task 08 uses the restricted-runtime prompt.

| Simulated condition | Submissions | Beat ordinary matching | Beat correlated matching | Beat the strongest archived non-oracle decoder |
| --- | ---: | ---: | ---: | ---: |
| Stationary controls (01–03) | 18 | 16 | 5 | 4 |
| Changed conditions (04–15) | 72 | 72 | 55 | 35 |

A submission can win in several columns. Each win means strictly fewer logical errors on the same 300,000 shots as the reference. On changed conditions, ordinary matching gave every submission a win. The stronger comparison split those 72 submissions into 35 wins and 37 losses. The strongest reference was chosen retrospectively for each task. The six submissions on a task share its simulated shots.

To reproduce the table, filter the linked matrix to the six models at High effort and the error-correction environment. Use the [reference error counts](../data/audits/qec-headroom-by-condition-c5b0cf3.csv) for each task. Count a win if the score exceeds one minus the reference errors divided by ordinary matching errors, allowing half a unit in the ninth decimal place for rounding. A zero score alone cannot distinguish a tie with ordinary matching from a loss.

## When a correct diagnosis falls short of repair

In the [82c387a score matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/82c387a421b0ec32db1be047001fc261b80e484b/data/audits/codex-52-task-effort-scores.csv), **197 of 214** submissions on changed conditions diagnosed the fault correctly. Of these, **73** missed a repair requirement. The [per-task counts](../data/audits/qec-diagnosis-and-repair-82c387a.csv) separate the full set from the same six High-effort models compared above. The two groups overlap.

| Outcome on simulated Tasks 04–15 | All graded | Of these, beat strongest reference | Matched High | Of these, beat strongest reference |
| --- | ---: | ---: | ---: | ---: |
| No report | 5 | 3 | 0 | 0 |
| Report submitted, diagnosis incorrect | 12 | 1 | 1 | 1 |
| Correct diagnosis, missed absolute repair threshold | 72 | 0 | 31 | 0 |
| Passed absolute threshold, missed relative threshold | 1 | 0 | 0 | 0 |
| Passed all five checks | 124 | 104 | 40 | 34 |
| Total | 214 | 108 | 72 | 35 |

The strongest archived non-oracle decoder is a retrospective comparison. Four submissions beat it despite a missing report or incorrect diagnosis. Conversely, 20 passed all five checks while making more errors than that reference. The numeric score measures error reduction against ordinary matching, floored at zero. It can be positive even when the report is missing.

The five checks cover report presence, whether the nominal model is adequate, diagnosis, absolute repair and relative repair. Diagnosis checks the scope and timing of the change and, where applicable, at least 50% overlap by Jaccard similarity between reported and affected qubits. The grader tracks the proposed mechanism separately. Absolute repair requires a correct diagnosis and at least half the gap from ordinary matching to the true-model correlated reference closed. When the stale fit loses accuracy, at least half that loss must also be recovered. Relative repair additionally requires at least 75% of the improvement over the stale fit achieved by the designated adaptive or pairwise reference.

In this frozen comparison, 191 of the 197 correct diagnoses also named the simulated fault mechanism correctly. Of the 124 submissions passing all five checks, 122 named it correctly (38 of 40 in the matched High panel). Replaying all five allowed mechanism labels for each of the 270 reports or missing-report defaults left every diagnosis decision unchanged. A diagnosis pass alone therefore establishes neither mechanism identification nor successful repair.

Tasks 04–05 have a fixed mismatch (38 grades). Tasks 06–15 have time-varying noise (176 grades). The 56 unchanged controls on Tasks 01–03 are separate. All 56 passed diagnosis and 48 passed all five checks. Task 08 uses its restricted-runtime prompt.

We rechecked all 270 archived results against the frozen scoring rules using the saved reports and error counts. All 210 retained work folders agreed with the archived report records, including all five missing reports. For the other 60, we used the archived report objects. The score CSV alone cannot reconstruct report decisions. Settings on a task share the same 300,000 simulated shots. These are descriptive counts, with no new model runs or grade changes.

## Same decoder predictions, different report checks

On simulated Task 14, GPT-6.2 Astra at Medium and Extra-high effort submitted different decoder programs. Both made exactly the same 300,000 binary predictions, including the same 305 errors. Both earned **64.20%**, the reduction from 852 errors with ordinary matching. Adaptive correlated matching made 298 errors.

Only the Medium run submitted the required diagnosis report. The Extra-high run reached the tool-call limit without one. We tested the effect of the report by running each frozen decoder again in isolation, this time removing the Medium report from one workspace and adding a copy to the other.

| GPT-6.2 Astra decoder | Report supplied to grader | Errors | Checks passed | Source |
| --- | --- | ---: | ---: | --- |
| Medium | Medium report | 305 | 5 of 5 | Original |
| Extra-high | None | 305 | 0 of 5 | Original |
| Medium | None | 305 | 0 of 5 | Replay control |
| Extra-high | Medium report | 305 | 5 of 5 | Replay control |

All four prediction sequences matched. The numerical score measures decoder performance. The five checks also require a report, a correct assessment of the nominal model and a correct diagnosis. Both repair checks depend on that diagnosis. A missing report leaves the model's understanding unknown. The controls test the grader and add no leaderboard entries.

We found this example by comparing the 274 verified QEC grades in the [fixed score matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/de355f9dcffa9e1ea004542c132875025784db92/data/audits/codex-52-task-effort-scores.csv). Grouping by model and task version, we compared every unordered pair of different reasoning efforts with the same prompt. Of 436 pairs, 121 tied on exact error count. Both runs passed all five checks in 117 ties, neither passed all five in three, and Task 14 was the sole split decision. We compared individual predictions for that split decision. Equal counts alone cannot establish identical predictions.

Among the other 315 pairs, the run with more errors was the sole pass in three comparisons. Two shared the same Task 14 submission and one involved Task 09. In each, the run with fewer errors lacked a report. These [per-task counts](../data/audits/qec-effort-pairs-de355f9.csv) use overlapping pairs and count errors before the score floor. They do not estimate a causal effect of reasoning effort. Reproducing the report checks and exact prediction comparison requires the archived submissions and grading data.

## When equal scores hide different predictions

In that snapshot, GPT-6.2 Astra and GPT-6.3 Astra had seven shared High-effort QEC grades. They had equal error counts on Tasks 01–06 and different counts on Task 15. We checked the six ties using the archived submissions, identical prompts and inputs within each task, and the frozen grading sandbox.

* On Tasks 01–03, both models reproduced nominal correlated matching on every shot.
* On Tasks 04 and 05, the two submissions again agreed on every shot. Both beat nominal correlated matching on each task.
* On Task 06, each submission made 1,670 errors. They agreed on 299,998 of 300,000 shots. Each was right once when the other was wrong. Reversing the order in which we ran the decoders reproduced both prediction sequences. We kept the shots in their original order.

The two models submitted different decoder source files for all six tasks. These comparisons cover the frozen shots only.

## How often a repair beats stronger baselines

On the 12 tasks with a changed noise model, **197 of 210** graded submissions beat ordinary matching. Of those 197, **160** also beat correlated matching and **104** beat the strongest archived non-oracle reference. Only two reproduced correlated matching shot for shot. The other 32 exact matches came from the three stationary controls, where the installed noise model was already adequate.

| Simulator condition | Graded | Beat none | Beat only ordinary | Beat ordinary and correlated only | Beat all three |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stationary controls (01–03) | 56 | 7 | 33 | 1 | 15 |
| Changed conditions (04–15) | 210 | 13 | 37 | 56 | 104 |
| All tasks | 266 | 20 | 70 | 57 | 119 |

Each submission appears in one category. A win requires strictly fewer logical errors on the same 300,000 simulated shots. A decoder can beat ordinary matching by using correlations alone. These comparisons do not isolate the effect of adapting to a change. The strongest reference was selected retrospectively, and multiple submissions share the same shots.

This snapshot uses the [December 11 matrix at c5b0cf3](https://github.com/itsloganmann/quantum-agent-bench-public/blob/c5b0cf3698ccca606df74ed7547ecfc4fdd19d00/data/audits/codex-52-task-effort-scores.csv) and the [per-task baseline counts](../data/audits/qec-headroom-by-condition-c5b0cf3.csv). To reproduce the win categories, compare each verified score with 1 minus the reference error count divided by the ordinary error count, allowing for nine-decimal rounding. Identical predictions require the separate shot-level check described above. The original grades are unchanged.

## Fresh simulation check on original tasks 07 and 09

We selected two unchanged decoders from the archived high-effort runs and first reproduced their frozen grades. We then evaluated them on two fresh 60,000-shot simulated draws per task using the original circuit conditions. Every comparison within a draw uses the same detector samples and logical outcomes. The known-model window receives the true circuit models and infers the state from the detector sequence. The labeled-state reference additionally receives the true noise state of every shot.

| Task and draw | Adaptive reference errors | Known-model window errors | Labeled-state reference errors | Archived agent errors | Agent errors prevented vs. adaptive |
| --- | ---: | ---: | ---: | ---: | ---: |
| Error correction 07, draw 1 | 1,852 | 1,843 | 1,312 | 1,316 | 536 |
| Error correction 07, draw 2 | 1,684 | 1,713 | 1,228 | 1,228 | 456 |
| Error correction 09, draw 1 | 674 | 610 | 479 | 621 | 53 |
| Error correction 09, draw 2 | 702 | 642 | 552 | 644 | 58 |

The archived GPT-6.2 Astra submission on task 07 and GPT-6.1 Sol submission on task 09 improved on the adaptive reference in both draws. The known-model window recovered less than half the labeled-state gain on each draw. These selected decoder replays show that both original simulated tasks can measure repair on fresh samples. They are outside the leaderboard and the frozen grades retain their original denominators.

## Fresh simulation transfer on original tasks 11 and 13

We fixed two archived high-effort submissions before drawing any new samples. These were selected from previously observed favorable comparisons. The original task 11 GPT-6.2 Sol submission reproduced 253 errors against 366 for adaptive matching. The original task 13 GPT-6.1 Sol submission reproduced 1,199 errors against 1,313. We evaluated the unchanged decoders on two fresh simulated draws per task, with 120,000 shots per draw. Within each draw both decoders saw the same detector records and were evaluated against the same logical labels.

| Task and draw | Adaptive errors | Archived decoder errors | Fixed errors | Introduced errors | Net errors prevented |
| --- | ---: | ---: | ---: | ---: | ---: |
| Error correction 11, draw 1 | 133 | 101 | 55 | 23 | 32 |
| Error correction 11, draw 2 | 159 | 114 | 69 | 24 | 45 |
| Error correction 13, draw 1 | 524 | 504 | 124 | 104 | 20 |
| Error correction 13, draw 2 | 509 | 493 | 122 | 106 | 16 |

Both selected submissions made fewer logical errors than adaptive matching on both preselected draws. These paired counts describe transfer to fresh samples from the original simulator processes, with 480,000 shots across the four comparisons. The frozen leaderboard grades retain their original samples and denominators.
