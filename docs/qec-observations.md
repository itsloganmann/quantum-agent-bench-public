# Reduced observations and complete model panels

[All decoder studies](qec-baseline-calibration.md) · [Tool limits](qec-tool-budget.md)

## Reduced-observation QEC calibration v1

The agent receives detector counts and correlations from 768 fit shots and 768 separate validation shots in each of three windows. Each output describes the noise and can make at most two decoder adjustments. The pooled comparison decoder uses the same visible shots and the same two-adjustment limit. The scoring also checks against the installed decoder and a fit-plus-validation comparator. On this case, the fit-plus-validation comparator retained the installed settings.

We locked the fitted reference before measuring it on separate development samples. It prevented 4,355 and 4,466 logical errors relative to the pooled decoder on two independent development draws. A separate stationary control failed the repair qualification. Development and grading samples use distinct seeds.

The table reports two independent grading draws of 4.8 million simulated shots per window. Within each draw, the compared decoders saw the same shots. The repair half of the grade requires confirmed improvement over every comparator and limits deterioration in any single window.

| High-effort model or policy | Composite score | Logical errors prevented vs. pooled decoder, draw 1 / draw 2 | Repair gate |
| --- | ---: | ---: | --- |
| GPT-6.2 Astra | 47.72% | 3,394 / 3,309 | Missed on both draws |
| GPT-6.2 Sol | 47.79% | 878 / 872 | Missed on both draws |
| GPT-6.1 Terra | 45.41% | 1,980 / 1,776 | Missed on both draws |
| GPT-6.1 Sol | 48.02% | 878 / 872 | Missed on both draws |
| GPT-6 Astra | 47.86% | 878 / 872 | Missed on both draws |
| GPT-6 Sol | 47.86% | 1,305 / 1,167 | Missed on both draws |
| GPT-6 Luna | 22.54% | -4,525 / -4,735 | Missed on both draws |
| GPT-5.6 Luna | 77.14% | 3,835 / 3,622 | Passed on both draws |
| Fitted reference policy | — | 4,411 / 4,182 | Passed on both draws |

GPT-6.2 Astra and Sol both passed the repair checks against the installed decoder. They missed the confidence-adjusted relative-gain requirement against the pooled decoder. GPT-5.6 Luna earned 47.32 of 50 repair points and cleared all comparison gates on both draws. We independently replayed all eight grades and linked 37 deductions to the submitted decisions. The full panel uses the same inputs, task and rubric.

This is a one-case simulation calibration of the reduced-observation version. It is separate from the original 15-task study and the 51-task leaderboard.

### Extra-high effort on the reduced-observation case

Seven of eight extra-high attempts returned a scorable submission on the same input and rubric. Every grade independently replayed on the same two grading draws used for the high-effort comparison. The eighth attempt timed out without a verified terminal answer.

| Model | Composite score | Logical errors prevented vs. pooled decoder, draw 1 / draw 2 | Repair gate |
| --- | ---: | ---: | --- |
| GPT-6.2 Astra | 97.87% | 5,971 / 5,678 | Passed on both draws |
| GPT-6.2 Sol | 47.74% | 1,662 / 1,494 | Missed on both draws |
| GPT-6.1 Terra | 47.86% | −724 / −783 | Missed on both draws |
| GPT-6.1 Sol | 47.87% | 2,399 / 2,260 | Missed on both draws |
| GPT-6 Astra | 47.72% | 878 / 872 | Missed on both draws |
| GPT-6 Sol | 47.86% | −3,249 / −3,756 | Missed on both draws |
| GPT-6 Luna | 26.52% | −7,615 / −7,622 | Missed on both draws |
| GPT-5.6 Luna | Unscored | — | — |

Astra earned all 50 repair points and exceeded the target of a score below 80%. This supplementary result measures difficulty on one synthetic case.

### Max effort on the reduced-observation case

Two of eight Max-effort attempts returned a scorable submission on the same case and rubric. Each grade independently replayed on the same two held-out simulated draws as the high and extra-high cohorts. Four attempts timed out without a verified terminal answer. Two attempts used tools outside the task contract and were excluded from grading.

| Model | Composite score | Net logical errors prevented vs. pooled decoder, draw 1 / draw 2 | Repair gate |
| --- | ---: | ---: | --- |
| GPT-6 Luna | 92.00% | 3,835 / 3,622 | Passed on both draws |
| GPT-6 Sol | 47.86% | 1,317 / 1,201 | Missed on both draws |

GPT-6 Luna submitted the same deployment policy as GPT-5.6 Luna did at high effort and earned the same 47.32 of 50 repair points. Its strength estimates raised the diagnosis score from 29.83 to 44.68 of 50 points. The 92.00% composite exceeds the target of a score below 80% on this supplementary calibration. GPT-6 Sol reduced logical errors on both draws and earned zero repair points because both comparisons missed the confidence-adjusted relative margin. These are results on one supplementary synthetic case, separate from the benchmark scorecard.

## GPT-6.3 Astra at High effort on original error correction 13

The decoder report correctly identified a moving gate fault and localized all affected qubits. The decoder made 1,568 logical errors on 300,000 frozen simulated shots. That gives a **20.49%** reduction from the 1,972 errors with ordinary matching. Both repair checks failed.

The absolute check required a correct diagnosis and recovery of at least half of each gap to the reference given the true regime (1,155 errors). That meant preventing at least 409 errors against ordinary matching and 174 against nominal correlated matching. The submission prevented 404 against ordinary matching and added 66 against correlated matching. The relative check also requires the absolute check to pass. Its additional requirement of 142 fewer errors than correlated matching was weaker on this task. Each row below counts changes on the same shots. Positive net values favor the submission.

| Comparison | Errors | Fixed by submission | Introduced by submission | Net prevented |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 1,972 | 1,075 | 671 | +404 |
| Nominal correlated matching | 1,502 | 442 | 508 | -66 |
| Adaptive correlated matching | 1,313 | 351 | 606 | -255 |
| Matching given the true regime | 1,155 | 185 | 598 | -413 |
| Same decoder using only current and earlier shots | 1,580 | 110 | 98 | +12 |
| Same decoder using each shot in isolation | 1,749 | 572 | 391 | +181 |

The submitted decoder switched to its portable path in the grading environment. Forcing that path reproduced every graded prediction. It estimated the active fault from surrounding shots, then used correlated matching. In offline checks after grading, using both earlier and later shots prevented 12 net errors compared with using only earlier and current shots, and 181 compared with treating shots independently. The controls use the same held-out batch and do not add grades. Matching given the true regime has extra simulator information.

## GPT-6.3 Astra at High effort on original error correction 14

The submitted report correctly identified the moving gate fault and all affected qubits. On 300,000 frozen simulated shots the decoder made **302 logical errors**, a **64.55%** reduction from the 852 with ordinary matching. Both repair checks passed. Those checks require enough improvement over nominal correlated matching. A submission can pass and still make more errors than adaptive matching.

Each row compares the same shots. Positive net counts favor the submission.

| Comparison | Errors | Fixed by submission | Introduced by submission | Net prevented |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 852 | 683 | 133 | +550 |
| Nominal correlated matching | 458 | 218 | 62 | +156 |
| Adaptive correlated matching | 298 | 22 | 26 | -4 |
| Matching given the true regime | 302 | 0 | 0 | +0 |
| Same decoder using only current and earlier shots | 305 | 6 | 3 | +3 |
| Same decoder using each shot in isolation | 457 | 218 | 63 | +155 |

The submission and matching given the true regime agreed on every prediction. Of those two decoders, only the reference received the true regime labels. Identical predictions do not establish identical internal estimates. The submission estimated the fault from earlier and later observations in the batch. Forcing its portable correlated matching path reproduced every graded prediction. The decoder used the full batch, so these results do not establish real-time performance. The last two rows are offline checks of how the decoder used surrounding observations. They add no grades.

### Seven complete High-effort QEC panels

GPT-6.3 Astra joins the six models in the earlier comparison. On the 12 changed conditions it beat ordinary matching 12 times, nominal correlated matching 11 times and the strongest archived non-oracle decoder eight times. The table counts strict wins across all seven models. Task 08 uses the accepted restricted runtime.

| Simulated condition | Grades | Beat ordinary matching | Beat nominal correlated matching | Beat strongest archived non-oracle decoder |
| --- | ---: | ---: | ---: | ---: |
| Stationary controls (01–03) | 21 | 19 | 5 | 4 |
| Changed conditions (04–15) | 84 | 84 | 66 | 43 |

The seven submissions on a task share its frozen shots. The strongest reference was selected retrospectively for each task. These are descriptive comparisons.
