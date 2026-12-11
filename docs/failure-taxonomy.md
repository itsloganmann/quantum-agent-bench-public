# Failure taxonomy

A failure receives one primary label. The L1/L2/L3 hierarchy is mutually exclusive and collectively exhaustive (MECE) **after passes and external invalidations are separated**. Multiple defects can occur in one trajectory; the priority rule assigns a single primary leaf rather than double counting them.

## Read the hierarchy

| L1: failure area | L2: failure class | L3: primary failure mode | Review n | Frozen-rule n |
|---|---|---|---:|---:|
| Execution / delivery | Budget or early stop | Budget exhausted |36|36|
| Execution / delivery | Budget or early stop | No submission |0|0|
| Execution / delivery | Scoring execution | Broken decoder |0|0|
| Decoder repair | Regression | Harmful decoder |72|72|
| Decoder repair | Insufficient update | Nominal unchanged |42|44|
| Decoder repair | Insufficient update | Plain fitted matching |116|117|
| Decoder repair | Insufficient update | Under-adapted |108|109|
| Diagnosis / report | Report correctness | Misdiagnosis |13|11|
| **Total failures** | | | **387** | **389** |

Population: all 533 current development episodes with exact-input transcript judgments. The review assigns 146 passes and 0 external exclusions; the frozen rule has 144 passes. Other cohorts have different task contracts and are shown separately in the [public analysis](failure-analysis/README.md) and paper appendix.

## Why a leaf applies

Apply the first applicable gate:

1. Separate external invalidations and joint passes.
2. If there is no scorable decoder: budget/deadline exhaustion first, then voluntary stop with no decoder, then a present but unscorable decoder.
3. If the measured repair is worse than nominal plain matching, label it harmful.
4. If repair passes but the fault report fails, label it misdiagnosis.
5. For remaining insufficient repairs, distinguish behaviorally nominal, fitted plain matching, and the remaining under-adapted category.

Nominal behavior uses at least 99.99% prediction agreement when recorded, with source inspection as a fallback. Decoder subtypes use implementation heuristics and can miss custom algorithms. The hierarchy partitions operational labels; it is not an independently validated causal theory.

The failed-check view keeps each measured shortfall alongside the single primary label. Trace each shortfall from the grader result to the last relevant recorded step and the terminal decision. A missing link is marked in the review. See the [failure analysis](failure-analysis/README.md).

## Evidence and limits

The review is score-aware and model-assisted. Four development labels contradict a measured repair floor; they remain raw, and they do not change frozen success scores. The 47 historical environment exclusions also remain recorded as a policy dispute. Current review coverage is 760/760 score-selected decoder episodes. The old hourly publisher and recurring launchers are stopped.

The [paper](../paper/workshop-20261111/Quantum_Agent_Bench.pdf) contains the hierarchy, distribution, and an exact visible tool-action excerpt with its quoted review label.

The [public report](failure-analysis/index.html) shows the scoring and review labels alongside two worked examples.

## Supplementary executable decoder audit

The [Max-effort reduced-observation calibration](qec-baseline-calibration.md#max-effort-on-the-reduced-observation-case) had two verified grades. GPT-6 Luna’s final policy matched the archived high-effort policy from GPT-5.6 Luna. All of the score difference came from the reported strengths of the noise shifts. GPT-6 Sol spent both deployment adjustments in the earlier two windows. Its improvement missed the confidence-adjusted repair margin on both draws, which explains the 50-point repair deduction. Four timeouts and two attempts that used tools outside the task contract are unscored.

For a graded decoder that passes its binary report and repair checks, the remaining logical error count can still explain a partial score. On original task 04, the last visible decisions specified a device-wide readout-noise fit and submitted executable decoders. An offline fallback control reproduced every scored prediction. Restoring the nominal readout setting inside that fallback then isolated the contribution of the fit. This is a partial-score attribution on a separate cohort, outside the failure population above. [Matched counts and control](qec-baseline-calibration.md#what-produced-the-improvement-on-task-04)

On the first three stationary controls, all six submissions correctly accepted the nominal noise model. Four produced the same predictions as nominal correlated matching. On task 02, Sol’s fallback used agreement between two variants of matching and retained nominal predictions when the variants disagreed. On task 03, Sol used evidence from the other syndrome sector to refine close or conflicting decisions. Each strategy reduced errors on the frozen shots. [Paired outcomes](qec-baseline-calibration.md#extra-high-effort-on-three-original-stationary-controls)

On original task 01 at max effort, Astra and Sol reported the nominal noise model adequate and passed all five frozen checks. Astra used nominal correlated matching with an optional native refinement. Sol used a likelihood decoder with correlated matching as the fallback. A separate paired replay for each submission disabled its optional component and reproduced every prediction on the frozen sample. [Scores and paired control](qec-baseline-calibration.md#max-effort-on-original-error-correction-01)

On original task 02 at max effort, Astra delivered its report and decoder and passed all five frozen checks. The final decoder used correlated matching and screened shots for ambiguity before refining the selected logical predictions. The same-shot control kept the screen and initial decisions. Disabling only refinement added 26 net logical errors. [Details and comparator counts](qec-baseline-calibration.md#max-effort-on-original-error-correction-02)

Sol's saved original task 02 report and decoder passed all five checks at max effort after an interrupted model capture. The final rule overrode initial predictions for selected ambiguous shots using matching and likelihood scores. Removing just that assignment added 13 net errors. The 38 remaining errors account for the partial score. [Score and paired control](qec-baseline-calibration.md#max-effort-on-original-error-correction-02)

On original task 03 at max effort, Astra and Sol each accepted the nominal noise model and passed all five checks. Each submitted a correlated decoder with a likelihood refinement for selected shots. The final predictions from each decoder matched every nominal correlated prediction on the frozen sample. Each submission's 53 remaining errors determine its partial score. [Score and prediction comparison](qec-baseline-calibration.md#max-effort-on-original-error-correction-03)

On original task 04 at max effort, Astra and Sol each reported the readout-noise shift and passed all five checks. The final fitted noise rate accounts for 1,074 net fewer errors per decoder in the fallback controls. The remaining 3,462 errors against an ordinary nominal count of 4,870 explain the 28.91% score. [Score and matched control](qec-baseline-calibration.md#max-effort-on-original-error-correction-04)

On original task 05, both models updated the decoder around a localized noise source and passed the binary checks. When the optional native search was disabled, the submitted predictions reproduced exactly. Restoring nominal noise showed how many errors the localized fit fixed and introduced. The remaining errors account for the partial scores. [Paired scores and ablations](qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-05)

On original task 05 at max effort, Astra and Sol each submitted a local noise fit and passed all five frozen checks. Disabling the optional native search reproduced every scored prediction for each decoder. Sol's final rule checked local detector activity, selected the fitted circuit, and decoded with correlated matching in the fallback. Restoring the nominal circuit inside each fallback removed the local fit's measured gain of 1,847 net errors. The remaining 1,933 errors per decoder account for the partial scores. [Scores and matched controls](qec-baseline-calibration.md#max-effort-on-original-error-correction-05)

On original task 06 at max effort, Astra and Sol passed all five checks, with 1,669 and 1,612 logical errors remaining. Both fallbacks used preceding and following shots to choose between nominal and fitted circuits. Sol's final decision used the smoothed state to route shots to separate correlated matchers. For both submissions we held the fitted circuits, local evidence and stationary priors fixed. Without neighboring shots Astra made 61 more errors and Sol made 128 more. [Scores and matched controls](qec-baseline-calibration.md#max-effort-on-original-error-correction-06)

On original task 06, both submissions diagnosed a localized noise burst and applied different decoding models in the quiet and noisy periods. Their final assessed outputs passed all binary checks. The native-disabled control preserved every prediction. Within each fallback, removing context from neighboring shots increased the logical error count. The remaining errors after repair account for the partial scores. [Paired scores and ablations](qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-06)

At Max effort on original task 07, Sol saved both required artifacts before reaching the tool-call limit. All five checks passed on independent replay. The final decoder used neighboring shots to infer the noise state and weighted the matching predictions of plausible states. Removing the neighboring-shot context caused 1,268 more errors while keeping the fitted local evidence. Keeping context and selecting just the most probable state caused one more error. The final 8,783 errors account for the partial score. [Score and matched controls](qec-baseline-calibration.md#max-effort-on-original-error-correction-07)

At Max effort on original task 09, Astra kept refining and testing the submitted decoder through its final tool calls. The required report was still unwritten at the tool limit. The retained decoder made 3,383 logical errors for a numeric score of 41.01%, while all five report-related checks failed. Disabling the native option preserved every prediction. Removing neighboring-shot context within that fallback added 238 net errors on the same frozen shots. [Score and matched control](qec-baseline-calibration.md#max-effort-on-original-error-correction-09)

On the same original Task 09 shots, Sol retained its temporal noise-state estimator and combined path scores across plausible states. The last artifact action saved the diagnosis and checked the agent's own simulation. Diagnosis and adequacy passed. The submitted decoder closed 41.19% of the drift gap on the frozen shots, missing both repair checks. A matched fallback replay with independent shot evidence and the same fitted circuits and prior made 87 fewer errors. This isolates a contribution from the submitted temporal rule on this sample. [Score and matched control](qec-baseline-calibration.md#max-effort-on-original-error-correction-09)

On original tasks 07 and 09, the three submissions diagnosed moving noise and used the order of shots to infer changing regimes. Sol used a fitted classifier and combined predictions over plausible regimes on task 09. Every graded submission passed the binary checks. Remaining errors account for the partial scores. Separate controls isolated the effect of neighboring shots. Context improved Sol's task 07 decoder and Astra's task 09 decoder, and added ten net errors to Sol's task 09 decoder on the same shots. [Paired scores and controls](qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-07-and-09)

On the accepted restricted-runtime version of task 08, Astra and Sol delivered a report and a working decoder. Both passed all five frozen checks. Astra's final decoder assigned noise states from ordered shots and added a likelihood adjustment to ambiguous matching decisions. Disabling only that adjustment introduced 552 net logical errors. Sol's final decoder fit noise states from groups of consecutive shots and matched each inferred state under a separate noise model. [Scores and paired control](qec-baseline-calibration.md#extra-high-effort-on-the-restricted-runtime-version-of-error-correction-08)

At Max effort on original task 10, Astra kept the ordered noise-regime path and saved its diagnosis. All five checks passed. Sol saved a correct moving-noise diagnosis and decoded with a temporal mixture that retained an extra regime with weaker evidence. Both repair checks failed on the held-out shots. The isolated fallback controls reproduced both scores. Ordered context reduced errors for both submissions. Removing Sol's extra regime while retaining the others reduced errors by 24, leaving 2,209 errors. [Scores and controls](qec-baseline-calibration.md#max-effort-on-original-error-correction-10)

At Extra-high effort on original task 10, both models diagnosed moving noise. Sol selected a noise regime from the ordered syndromes, then decoded each regime with a fitted matching graph and an optional native refinement. Its visible validation compared 41 errors with 50 for nominal correlated matching on 20,000 shots. On the 300,000 held-out simulator shots the same submission made 2,229 errors, 12 more than nominal correlated matching, and missed both repair checks. Disabling native refinement preserved that error count. Using each shot alone to select its regime added 433 errors. Astra passed the repair checks. [Scores and matched controls](qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-10)

At Max effort on original task 11, Astra and Sol inferred moving fault locations from the ordered observations and used correlated matching within each inferred state. Both passed all five frozen checks. Each made 369 errors, three more than adaptive matching. Their distinct submissions produced identical predictions. Disabling each native pass reproduced every prediction on the same 300,000 shots. [Score and refinement control](qec-baseline-calibration.md#max-effort-on-original-error-correction-11)

On original task 11, both submissions diagnosed localized bursts that changed location. Astra assigned states from the ordered data, matched shots within those states, and included an optional refinement for ambiguous logical predictions. Sol used state posteriors to combine predictions and summed alternative paths on selected ambiguous shots. Its report and diagnosis passed. Its 514 held-out errors exceeded the nominal correlated and adaptive error counts, and it missed both repair gates. Sol’s ambiguous-shot adjustment prevented 79 net errors in a separate control on the same grading shots. [Scores, baselines and control](qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-11)

On original task 12, both submissions correctly diagnosed moving bursts, assigned noise regimes from ordered detector data, and included extra computation for ambiguous logical predictions. Astra used a fitted matching graph per inferred state. Sol combined matching variants and evaluated possible fault paths on ambiguous shots. Both passed the frozen checks. The submitted decoders made eight and 138 fewer errors than adaptive matching on the same 300,000 shots. [Scores and baselines](qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-12)

At Max effort on original task 12, Astra's final report described a fault that moved across qubits. Its final validation reported four errors on 20,000 visible shots. It retained a decoder that selected a noise regime from ordered observations, applied correlated matching, and included optional likelihood refinement. On 300,000 grading shots it made 537 errors and missed both repair checks. Disabling only the final likelihood overrides, or disabling all native refinement, reproduced the submitted predictions exactly. [Score and matched controls](qec-baseline-calibration.md#astra-at-max-effort-on-original-error-correction-12)

Sol's Max-effort final report diagnosed the same moving noise and cited five errors on 20,000 visible validation shots. Sol retained regime-specific correlated matching with optional native posterior refinement. The submitted decoder made 536 errors on the frozen grading sample and missed both repair checks. The matched fallback preserved every prediction, and the two Max decoders disagreed on three of 300,000 predictions. [Score and paired comparison](qec-baseline-calibration.md#sol-at-max-effort-on-original-error-correction-12)

On original task 13 at Max effort, Sol's final message cited a lower logical error rate on its own validation simulation. It retained a rule that combined predictions across likely moving-fault regimes. The frozen grader confirmed the diagnosis, with 1,449 logical errors and both repair checks missed. Removing the residual weights or replacing the search within each regime with correlated matching separately preserved every prediction. [Frozen score and controls](qec-baseline-calibration.md#sol-at-max-effort-on-original-error-correction-13)

Astra's Max-effort final message cited 40 errors on 20,000 labeled validation shots from the simulator. It retained a decoder that tracked candidate gate faults and could use a native probability-summing search. Forcing the fallback to select the leading regime and use correlated matching reproduced all 300,000 frozen predictions. The submission made 1,488 logical errors and missed both repair checks. [Frozen score and paired control](qec-baseline-calibration.md#astra-at-max-effort-on-original-error-correction-13)

On original task 14 at Max effort, Sol's final message cited two errors on its separate 20,000-shot validation sample. The final decoder inferred quiet and burst states jointly across blocks and used correlated matching for the chosen state. The submission passed all five frozen checks with 302 errors. The control with independent block assignments made 436 errors. [Frozen score and paired controls](qec-baseline-calibration.md#sol-at-max-effort-on-original-error-correction-14)

Astra's Max decoder inferred active gate states from ordered detector observations and used the correlated matcher for each selected state. Its final message reported two errors on the separate 20,000-shot validation sample. Forcing the matching-only path preserved all 300,000 frozen predictions. The submission passed all five checks with 308 logical errors. [Frozen score and paired controls](qec-baseline-calibration.md#astra-at-max-effort-on-original-error-correction-14)

On original task 13, Astra delivered its diagnosis and decoder and passed all five frozen checks. Sol’s submitted decoder used an optional native backend. Its last visible update reported ongoing validation and timing, and its final tool action checked the validation output. The rollout reached its tool-call limit with the required report still unwritten. The missing report led to failed diagnosis and adequacy checks, and the diagnosis requirement blocked both repair checks. Sol’s decoder still made 205 fewer errors than adaptive matching. Removing the native search dependency added 404 logical errors on the same shots. [Scores and paired control](qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-13)

On original task 14, Astra's last visible update described testing a second decoding pass. It reached the tool-call limit during decoder validation with the required report unwritten. Its default assessment failed the diagnosis and adequacy checks, and the diagnosis requirement blocked both repair checks. Its decoder made 305 logical errors. Sol delivered its decoder and report and passed all five frozen checks. Its final correction for ambiguous matching decisions prevented 40 net errors on the same shots in a separate control. [Scores and paired control](qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-14)

On original task 15, Astra submitted its decoder and report and passed all five checks. Sol's last visible update described testing state tracking for recurring gate noise. The submitted decoder selected the highest-posterior state for each shot and ran the corresponding correlated matcher. Its report, diagnosis and adequacy checks passed. The terminal decoder made 415 logical errors, 14 more than nominal correlated matching and 106 more than adaptive correlated matching. It failed the absolute repair gate, which also prevented the relative repair check from passing. [Scores and baseline counts](qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-15)
