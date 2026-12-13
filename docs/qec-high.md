# High effort on tasks 01 to 12

[All decoder studies](qec-baseline-calibration.md) · [Tool limits](qec-tool-budget.md)

## GPT-6.3 Astra at High effort on original error correction 12

A correct diagnosis described the fault locations in the 20,000 visible deployment shots. The simulated fault moved again in the grading batch. On those 300,000 shots, the submitted decoder made **353 logical errors** and passed all five checks. Its **64.31%** score measures the reduction from 989 errors with ordinary nominal matching.

We tested whether the locations in the report were enough. In a copy of the graded decoder, we disabled the search for additional sites and kept the same two-sided smoothing and correlated matching. Errors rose to 565. Restoring the search fixed 268 errors and introduced 56. All 324 changed predictions occurred on shots with an active fault outside the reported locations. We used the simulator's fault labels only after prediction for this breakdown.

| Comparison with the submitted decoder | Reference errors | Errors fixed | New errors | Net reduction |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 989 | 770 | 134 | 636 |
| Nominal correlated matching | 560 | 267 | 60 | 207 |
| Adaptive correlated matching | 361 | 25 | 17 | 8 |
| Matching given the true noise regime | 353 | 0 | 0 | 0 |
| Reported locations only, two-sided smoothing | 565 | 268 | 56 | 212 |
| Reported locations only, forward filtering | 563 | 264 | 54 | 210 |
| Reported locations only, single-shot inference | 595 | 309 | 67 | 242 |

The submission matched every prediction of the reference given the true regime. That reference uses a particular matching algorithm, so agreement on one batch does not establish optimality. Against adaptive matching, the strongest archived reference without those labels, the submission fixed 25 errors and introduced 17.

The grader used the portable matching path. A separate check confirmed that native refinement was unavailable and reproduced every graded prediction. The submission could examine later shots when estimating earlier states. The last three rows are offline controls run after grading. They add no leaderboard entries and establish no real-time or hardware result.

## GPT-6.3 Astra at High effort on original error correction 11

GPT-6.3 Astra correctly diagnosed the moving fault and passed all five checks. Its decoder made 369 logical errors on 300,000 frozen simulated shots. The **58.12%** score measures the reduction from ordinary nominal matching. Adaptive correlated matching, the strongest archived non-oracle reference, made 366 errors on the same shots.

The grader used the portable matching fallback. An isolated check confirmed the native library was unavailable during grading. Forcing the fallback reproduced all 300,000 predictions. The model's development tests used different data.

| Paired comparison with the 369-error submission | Reference errors | Errors fixed | New errors | Net reduction |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 881 | 659 | 147 | 512 |
| Nominal correlated matching | 509 | 205 | 65 | 140 |
| Adaptive correlated matching | 366 | 24 | 27 | -3 |
| Select a fault state per shot without neighboring evidence | 527 | 248 | 90 | 158 |
| Select a fault state with forward filtering only | 369 | 7 | 7 | 0 |

The last two rows are post hoc controls using the same state-specific matchers. One chose a state from each shot alone. The other used earlier shots as well. The submitted decoder also used later observations when reconstructing the state sequence, so this is an offline comparison. Both the forward-only control and the submission made 369 errors. Their predictions differed on 14 shots, with seven corrections and seven new errors.

The stale fit made 509 errors and the true-model correlated reference made 368. The submission recovered 140 of the 141-error gap. It cleared the absolute threshold of 71 errors and the relative threshold of 108, which requires at least 75% of the adaptive decoder's 143-error reduction.

## GPT-6.3 Astra at High effort on original error correction 10

GPT-6.3 Astra correctly identified the moving fault and passed all five checks. It made 1,425 logical errors on 300,000 frozen simulated shots. Its **47.69%** score measures the reduction from ordinary nominal matching. Adaptive correlated matching, the strongest archived non-oracle reference, made 1,474 errors on the same shots. A [paired replay](qec-repairs.md#did-tied-decoders-make-the-same-mistakes-on-task-10) traced the 49-error difference to 141 errors fixed and 92 introduced.

The frozen grader used the submission's portable matching fallback. An isolated replay that required the native backend to be unavailable succeeded. Forcing the fallback reproduced all 300,000 predictions. The model's separate development simulation used a compiled kernel and different shots.

| Paired comparison with the 1,425-error submission | Reference errors | Errors fixed | New errors | Net reduction |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 2,724 | 1,770 | 471 | 1,299 |
| Nominal correlated matching | 2,217 | 1,056 | 264 | 792 |
| Adaptive correlated matching | 1,474 | 141 | 92 | 49 |
| Select a fault state per shot without neighboring evidence | 2,369 | 1,268 | 324 | 944 |
| Select a fault state with forward filtering only | 1,431 | 18 | 12 | 6 |

The last two rows are post hoc controls using the same state-specific matchers. Selecting a state from each shot alone removed the chain prior and neighboring evidence. Allowing earlier shots through forward filtering recovered most of the difference. Using later shots as well fixed 18 errors and introduced 12 relative to forward filtering. This six-error difference describes one offline simulation.

The stale fit made 2,217 errors and the true-model correlated reference made 1,423. The submission recovered 792 of the 794-error gap. It cleared the absolute threshold of 397 errors and the relative threshold of 558, which requires at least 75% of the adaptive decoder's 743-error reduction.

### Which errors did the submission fix?

On **913 shots**, all three reference decoders made the same mistake. The High submission corrected 52 of those mistakes. It also introduced 39 errors on the 296,399 shots that all three references got right. That leaves **13 fewer errors** where the references agreed.

The other **36 fewer errors** came from the 2,688 shots where the references disagreed. Relative to adaptive correlated matching, the submission fixed 89 errors and introduced 53 there.

We verified the hashes of the four archived prediction sequences and compared them in the original shot order. The two right columns split each group by the outcome of the High submission.

| Ordinary nominal | Nominal correlated | Adaptive correlated | High correct | High wrong |
| --- | --- | --- | ---: | ---: |
| Correct | Correct | Correct | 296,360 | 39 |
| Correct | Correct | Wrong | 56 | 155 |
| Correct | Wrong | Correct | 372 | 21 |
| Correct | Wrong | Wrong | 17 | 256 |
| Wrong | Correct | Correct | 1,087 | 9 |
| Wrong | Correct | Wrong | 16 | 61 |
| Wrong | Wrong | Correct | 615 | 23 |
| Wrong | Wrong | Wrong | 52 | 861 |

To reproduce any comparison, sum the High correct column where the chosen reference was wrong, then subtract the High wrong column where it was correct. For adaptive matching this gives 141 − 92 = 49. On the 2,688 disagreements, High agreed with the ordinary decoder 538 times, the nominal correlated decoder 1,459 times and the adaptive decoder 2,546 times. These counts overlap because two of the three binary predictions match on each disagreement.

We used only the reference predictions to identify disagreements, then used grading labels to count gains and losses. This retrospective check describes which errors changed on this batch and cannot identify why the decoder changed them or predict the result on a new batch.

## GPT-6.3 Astra at High effort on original error correction 09

GPT-6.3 Astra correctly identified the persistent and intermittent faults. It scored **34.47%** by preventing 1,977 net logical errors relative to ordinary matching on 300,000 frozen simulated shots. It missed both repair thresholds. Adaptive correlated matching, the strongest archived non-oracle reference, made 3,394 errors, 364 fewer than the submission. That comparison uses totals on the same sample.

The isolated grading replay used the submitted decoder's portable matching fallback. We verified that the native backend did not load in this replay. Forcing the fallback reproduced all 300,000 predictions. The model's separate development simulation used different shots. Only the frozen grader result counts.

| Paired comparison with the 3,758-error submission | Reference errors | Errors fixed | New errors | Net reduction |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 5,735 | 3,575 | 1,598 | 1,977 |
| Nominal correlated matching | 4,610 | 2,166 | 1,314 | 852 |
| Select a fault state per shot without neighboring evidence | 4,488 | 1,789 | 1,059 | 730 |
| Select a fault state with forward filtering only | 3,769 | 277 | 266 | 11 |

The last two rows are offline controls. We changed only how the fallback selects a fault state, retaining its batch-level check and state-specific matchers. Using both earlier and later shots instead of forward filtering alone fixed 277 errors and introduced 266. The 11-error difference is descriptive on this batch.

The stale fit made 4,610 errors and the true-model correlated reference made 2,539. The submission recovered 852 of the 2,071-error gap (41.14%). The absolute check required at least 1,036. The relative check also required at least 75% of the adaptive decoder's 1,216-error reduction, or 912. The submission fell short on both measures.

## GPT-6.3 Astra at High effort on restricted-runtime error correction 08

GPT-6.3 Astra passed all five checks and scored **65.33%**. The decoder identified stretches of increased noise and used correlated matching within each stretch. For uncertain predictions it compared the likelihoods of two possible logical outcomes by summing over plausible fault patterns.

On 300,000 frozen simulated shots the decoder made 1,245 logical errors. Adaptive correlated matching, the strongest archived non-oracle reference, made 2,092. A later [paired replay](qec-repairs.md#what-improved-on-task-08) found that High fixed 1,143 adaptive errors and introduced 296.

| Paired comparison | Reference errors | Errors fixed | New errors | Net reduction |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 3,591 | 2,718 | 372 | 2,346 |
| Nominal correlated matching | 2,724 | 1,817 | 338 | 1,479 |
| Adaptive correlated matching | 2,092 | 1,143 | 296 | 847 |
| Same decoder before likelihood refinement | 1,804 | 823 | 264 | 559 |

In a separate replay we kept the same noise estimates and stopped after matching. Refining uncertain predictions prevented 559 net errors. The decoder uses the full batch to locate changes, so this is an offline comparison.

## GPT-6.3 Astra at High effort on original error correction 07

GPT-6.3 Astra passed all five checks and scored **58.19%**. Its decoder estimated where bursts of noise occurred and how long they lasted. On 300,000 frozen simulated shots it made 6,767 logical errors. Adaptive correlated matching, the strongest archived non-oracle reference, made 9,394. The difference of 2,627 compares totals on this sample.

| Paired comparison | Reference errors | Errors fixed | New errors | Net reduction |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 16,187 | 12,072 | 2,652 | 9,420 |
| Nominal correlated matching | 15,950 | 11,588 | 2,405 | 9,183 |
| Same decoder with forward filtering only | 6,833 | 109 | 43 | 66 |
| Same decoder without smoothing across shots | 7,905 | 1,841 | 703 | 1,138 |

The grader used the correlated matching fallback. We held the fitted locations, noise models and per-shot evidence fixed. Using adjacent shots in both directions prevented 1,138 net errors compared with using each shot’s evidence alone. Adding the backward pass to the forward filter accounted for 66 of those net errors. Even the forward-only control used the whole batch to locate faults, so all three variants are offline.

## GPT-6.3 Astra at High effort on original error correction 06

GPT-6.3 Astra passed all five checks and scored **46.63%**. Its decoder used neighboring shots to estimate when a localized fault was active. On 300,000 frozen simulated shots it made 1,670 logical errors. Adaptive correlated matching, the strongest archived non-oracle reference, made 1,717. The difference of 47 is a comparison of totals on this sample.

| Paired comparison | Reference errors | Errors fixed | New errors | Net reduction |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 3,129 | 2,060 | 601 | 1,459 |
| Nominal correlated matching | 2,345 | 997 | 322 | 675 |
| Same decoder without neighboring shots | 1,752 | 142 | 60 | 82 |

The grading sandbox used the correlated matching fallback. To isolate the contribution of neighboring shots, we kept the two fitted noise regimes and the evidence from each shot fixed and removed smoothing across shots. Restoring smoothing changed 202 predictions. It used both preceding and following shots, so these results describe offline decoding.

## GPT-6.3 Astra at High effort on original error correction 05

GPT-6.3 Astra passed all five checks and scored **54.69%**. It identified a localized increase in noise and adjusted the decoder. On 300,000 frozen simulated shots, the adjusted decoder made 1,933 logical errors compared with 4,266 for ordinary matching.

| Reference | Reference errors | Errors fixed | New errors | Net reduction |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 4,266 | 3,094 | 761 | 2,333 |
| Nominal correlated matching | 3,780 | 2,469 | 622 | 1,847 |
| Fitted pairwise matching | 2,143 | 634 | 424 | 210 |

A separate replay in the grading sandbox confirmed that the decoder used its correlated matching fallback. Reconstructing the fitted noise adjustment independently reproduced every prediction. The optional compiled search did not contribute to the measured score. The 210-error reduction against the strongest archived non-oracle reference describes this frozen sample.

## GPT-6.3 Astra at High effort on original error correction 04

GPT-6.3 Astra passed all five checks and scored **28.91%**. It identified a change in readout noise and adjusted the matching decoder. The score measures the reduction from 4,870 ordinary matching errors to 3,462 on 300,000 frozen simulated shots.

| Reference | Reference errors | Errors fixed | New errors | Net reduction |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 4,870 | 2,171 | 763 | 1,408 |
| Nominal correlated matching | 4,536 | 1,682 | 608 | 1,074 |
| Fitted pairwise matching | 3,631 | 683 | 514 | 169 |

The submitted code also included a compiled likelihood search. An isolated replay confirmed that the grader used the fallback. Independently reconstructing correlated matching with the submitted readout adjustment reproduced every prediction. The 169-error improvement over the strongest archived non-oracle reference describes this frozen sample.

## GPT-6.3 Astra at High effort on original error correction 03

On this stationary simulation, the submission correctly diagnosed the nominal model as adequate and passed all five checks. Its **68.64%** score is the relative reduction in logical errors from 169 to 53 on 300,000 frozen shots. It corrected 137 errors made by ordinary matching and introduced 21 others.

The submitted decoder included a compiled likelihood search. An isolated replay checked that the search was unavailable under the frozen grader. The fallback matched nominal correlated matching on every shot. The strongest archived comparison decoder made 52 errors. The score therefore measures improvement over ordinary matching. It provides no evidence that the compiled search improved the result.

## GPT-6.3 Astra at High effort on original error correction 02

On this stationary simulator control, GPT-6.3 Astra correctly reported that the nominal model was adequate and passed all five checks. It made 64 logical errors on 300,000 frozen shots. Against ordinary matching, it corrected 133 errors and introduced 25. Its **62.79%** rubric score measures the net reduction of 108 errors from the original 172.

The submission screened uncertain cases for a compiled likelihood search. In a replay under the frozen grader, the screened set was nonempty and the compiled kernel was unavailable. The fallback agreed with nominal correlated matching on every shot. A pairwise-correlation decoder fitted on calibration data made 63 errors on the same sample.

## GPT-6.3 Astra at High effort on original error correction 01

GPT-6.3 Astra scored **25.40%** and passed all five checks, including the unchanged-device diagnosis. It made 749 logical errors on 300,000 frozen simulated shots. Ordinary nominal matching made 1,004 errors and the calibration-refit comparator made 734. The 25.40% score is the reduction in errors from ordinary nominal matching, calculated as (1,004 − 749) / 1,004. The submitted decoder corrected 53 shots that the refit missed and missed 68 that the refit corrected.

The submission included a compiled search and a correlated-matching fallback. A replay that stopped on entry to the search returned the same predictions as the submitted executable. Both exactly matched nominal correlated matching on all 300,000 shots under the existing grader.

## Max effort on original error correction 01

GPT-6.2 Astra and Sol each scored **25.40%** on the original stationary control at max reasoning effort. Both submissions passed all five frozen checks and replayed with 749 logical errors each on the same 300,000 simulated shots. Ordinary nominal matching made 1,004 errors, nominal correlated matching made 749, and the pairwise-correlation reference made 734 on the same shots.

Both models judged the installed noise model adequate. Astra used nominal correlated matching with an optional native refinement. Sol used a likelihood decoder with nominal correlated matching as the fallback. Disabling each submission's optional component preserved all 300,000 predictions in its paired replay. These comparisons describe the original stationary control on its frozen simulator sample. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)
