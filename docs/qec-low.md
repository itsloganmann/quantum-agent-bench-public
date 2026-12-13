# Low effort and tests on tasks 07 to 09

[All decoder studies](qec-baseline-calibration.md) · [Tool limits](qec-tool-budget.md)

## Low effort on the restricted runtime version of error correction 08

GPT-6.2 Astra scored **65.14%** and GPT-6.2 Sol scored **50.01%**. Both independently passed all five frozen checks. Each decoder saw the same 300,000 simulated grading shots. Astra made 1,252 logical errors and Sol made 1,795, versus 3,591 for ordinary nominal matching, 2,724 for nominal correlated matching, and 2,092 for adaptive correlated matching. The rubric uses ordinary nominal matching. The prompt version is the accepted restricted runtime revision.

## Low effort on original error correction 15

GPT-6.2 Astra scored **45.80%** with 413 errors. GPT-6.2 Sol scored **65.49%** with 263 errors and passed all five checks. On the same 300,000 frozen simulated grading shots, ordinary nominal matching made 762 errors, nominal correlated matching made 401, and adaptive correlated matching made 309. Sol prevented 46 net errors versus adaptive correlated matching. Astra passed report presence, diagnosis and adequacy, with −12.63% drift-loss recovery. It missed the absolute repair check and its dependent relative check.

Forcing nominal correlated matching made 401 errors. Switching to the submitted fault-state routing, before native refinement, made 413 errors. The routing corrected 16 predictions and introduced 28 new errors. Disabling the optional native refinement preserved all 300,000 predictions. [Decision and grading evidence](failure-taxonomy.md#supplementary-executable-decoder-audit)

Together these two tasks complete all 30 scheduled Low-effort settings. The scores use the established original or accepted prompt versions. The prospective five-shot deadline experiment uses a separate version.

## Low effort on original error correction 14

GPT-6.2 Astra scored **62.91%** with 316 logical errors and GPT-6.2 Sol scored **40.38%** with 508 errors on the same 300,000 original simulated grading shots. Ordinary nominal matching made 852 errors, nominal correlated matching made 458, and adaptive correlated matching made 298. Astra recovered 91.03% of the drift loss and passed all five checks. Sol passed report presence, diagnosis and adequacy. Its drift recovery was −32.05%, so it missed both repair checks.

Astra's final decoder weighted predictions across inferred fault states and refined ambiguous logical decisions using native likelihood evaluation. With the same inferred states, replacing that refinement with correlated matching made 540 errors. The refinement corrected 304 errors and introduced 80. Sol's use of shot order corrected 260 and introduced 110 versus choosing a fault state from each shot alone. Compared with forcing nominal-state matching, Sol's routed decoder corrected 73 and introduced 123 errors. [Decision and check attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Low effort on original error correction 13

GPT-6.2 Astra scored **23.88%** with 1,501 logical errors and GPT-6.2 Sol scored **25.91%** with 1,461 errors on the same 300,000 simulated grading shots. Ordinary nominal matching made 1,972 errors, nominal correlated matching made 1,502 and adaptive correlated matching made 1,313. Both submissions passed report presence, diagnosis and adequacy. Astra recovered 0.29% and Sol recovered 11.82% of the drift loss. Both fell below the 50% absolute repair gate, also blocking relative repair.

Astra's inferred-state routing corrected 378 errors and introduced 377 versus nominal-state matching. Sol weighted state-specific matching predictions using the ordered detector sequence. Its final report added evidence that shot order supported the fault diagnosis. Against independent-shot inference with the same prior, the ordered decoder fixed 447 errors and introduced 309. Sol's full state mixture fixed 389 and introduced 348 compared with nominal matching. For both models the optional native path changed zero predictions. [Decision and check attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Low effort on original error correction 12

GPT-6.2 Astra scored **64.31%** and passed all five frozen checks. GPT-6.2 Sol scored **49.75%** and passed the report, diagnosis and adequacy checks. Their independently replayed decoders made 353 and 497 logical errors on the same 300,000 original simulated shots. Ordinary nominal matching made 989 errors, nominal correlated matching made 560 and adaptive correlated matching made 361. Astra prevented eight net errors against adaptive matching and matched the error count of the decoder given the true regimes. The numerical grade uses ordinary nominal matching.

Sol recovered 30.43% of the drift loss. That fell below the 50% absolute requirement, so relative repair also failed. Disabling its optional native refinement reproduced every prediction. Within the matching-vote path, allowing the inferred-location routing corrected 51 predictions and introduced 26 errors compared with the same decoder forced into its nominal state. The Low panel has 22 verified grades across 30 scheduled settings. [Trajectory and checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Low effort on original error correction 11

GPT-6.2 Astra scored **64.47%** and passed all five frozen checks. GPT-6.2 Sol scored **40.07%** after passing the report, diagnosis and adequacy checks. The two independently replayed decoders made 313 and 528 logical errors, respectively, on the same 300,000 original simulated shots. Ordinary nominal matching made 881, nominal correlated matching made 509 and adaptive correlated matching made 366. Astra prevented 53 net errors against adaptive matching. The numerical grades divide errors prevented by the ordinary nominal error count.

Sol routed each shot to a correlated matcher for its inferred noise state. Holding every shot in the nominal state while retaining its correlated matcher made 509 errors. The submitted routing fixed 32 predictions and introduced 51 errors relative to that control. Its drift-loss recovery was −13.48%, below the 50% absolute requirement. The failed absolute check also blocked relative repair. The Low panel has 20 verified grades across 30 scheduled settings. [Trajectory and checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Low effort on original error correction 10

GPT-6.2 Astra scored **47.72%** and Sol scored **47.50%**. Both submitted valid reports, diagnosed the moving fault, and passed all five frozen checks. Their independently replayed decoders made 1,424 and 1,430 logical errors on the same 300,000 original simulated shots. Ordinary nominal matching made 2,724 errors, nominal correlated matching made 2,217, and adaptive correlated matching made 1,474. Astra and Sol prevented 50 and 44 net errors against the adaptive reference. The rubric divides errors prevented by the ordinary nominal error count.

Both submitted decoders used the detector sequence to estimate changing fault regimes before decoding. The Low panel has 18 verified grades across 30 scheduled settings. [Trajectory and checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Low effort on original error correction 09

GPT-6.2 Astra scored **33.29%** and Sol scored **33.48%**. Their submitted decoders made 3,826 and 3,815 logical errors versus 5,735 for ordinary nominal matching and 3,394 for adaptive correlated matching on the same 300,000 simulated shots. The numeric scores use ordinary nominal matching.

Both submitted a report, correctly called the nominal model inadequate and diagnosed moving noise. They recovered 37.86% and 38.39% of the drift loss. The frozen absolute check requires at least 50%, and the relative check requires the absolute check and at least 75% of the adaptive reference's recovery. Both repair checks failed.

Both used the ordered shot sequence to estimate the moving fault state. In the controlled replay, each decoder retained that state inference and stopped at its state-specific correlated matcher. The matching-only controls reproduced every submitted prediction for both models. [Trajectory and checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Low effort on original error correction 07

GPT-6.2 Sol scored **47.60%** and passed all five grading checks. It made 8,482 logical errors against 9,394 for adaptive correlated matching and 16,187 for ordinary nominal matching on the same 300,000 simulated shots. The score uses ordinary nominal matching.

The submitted decoder inferred a patch state from the whole ordered sequence and routed each shot to a state-specific decoder. Replacing the sequence decoder with independent patch decisions from the same detector evidence produced 9,843 errors. Holding the decoder in the nominal state reproduced all nominal correlated predictions. [Decision and checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Low effort on original error correction 07

GPT-6.2 Astra scored **54.65%** and passed all five frozen grading checks. Its decoder made 7,341 logical errors on 300,000 simulated shots, compared with 9,394 for adaptive correlated matching, 15,950 for nominal correlated matching, and 16,187 for ordinary nominal matching. The grade uses the reduction from ordinary nominal matching.

Astra inferred moving noise patches from detector activity. The decoder estimated the patch state using temporal context and weighted the predictions of fitted logical-error models by their inferred state probabilities. The independent replay included all 17 retained fitted-weight files. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Max effort on original error correction 07

GPT-6.2 Sol scored **45.74%** and passed all five frozen checks. It made 8,783 logical errors on the original 300,000 simulated grading shots. Ordinary nominal matching made 16,187 errors, nominal correlated matching made 15,950, and the offline adaptive comparator made 9,394. Sol prevented 611 net errors against adaptive matching. The benchmark score uses ordinary nominal matching as its denominator.

The capture reached its tool limit after saving the decoder and report. The exact files replayed independently. The submitted decoder used preceding and following shots to estimate the noise state, then combined matching predictions from plausible states. Removing neighboring-shot context while retaining the fitted circuits, local evidence and stationary prior raised the error count to 10,051. The submitted context rule corrected 3,071 predictions and introduced 1,803 errors, for 1,268 net errors prevented. Restricting the decoder to the most probable state while keeping context yielded 8,784 errors, a one-error difference on this sample. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on original error correction 07

GPT-6.2 Sol scored **46.77%** and passed all five frozen grading checks. Its decoder made 8,617 logical errors on the original 300,000 simulated shots. Ordinary nominal matching made 16,187 errors, nominal correlated matching made 15,950, and the archived adaptive comparator made 9,394. Sol made 777 fewer errors than adaptive matching. The grade uses ordinary nominal matching as its denominator.

Sol estimated the location of the moving fault from the ordered detector shots and weighted the corresponding matching predictions. On the same sample, the variant using independent per-shot evidence made 9,426 errors. The variant using the current and earlier shots made 8,659. Adding later shots corrected 375 predictions and introduced 333 logical errors, for a net reduction of 42. The variants kept the fitted circuits, detector likelihoods, transition rates and weighted matching rule. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Ultra effort on original error correction 07

GPT-6.2 Astra scored **60.81%** and passed all five frozen checks. Its decoder made 6,343 logical errors on the same original 300,000 simulated shots. Ordinary nominal matching made 16,187 errors, nominal correlated matching made 15,950, and the archived adaptive comparator made 9,394. Astra prevented 3,051 net logical errors relative to adaptive matching. The grade uses ordinary nominal matching as its denominator.

Astra combined location-specific predictions using an estimated noise state. It used a separate matching rule for persistent regions assigned to a location outside that model's fitted state list. Disabling the optional native search preserved every prediction. In that fallback, removing the separate rule raised errors to 7,408. The separate rule corrected 2,620 predictions and introduced 1,555 errors, for 1,065 net errors prevented. Replacing smoothing within the fitted states with independent per-shot evidence raised errors to 6,528. The smoothing prevented 185 net errors in that comparison. Each control changed one component while keeping the other enabled. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Ultra effort on original error correction 09

GPT-6.2 Astra scored **33.65%** on the original 300,000 simulated grading shots. It made 3,805 logical errors, compared with 5,735 for ordinary nominal matching, 4,610 for nominal correlated matching and 3,394 for the archived adaptive decoder. The grade reflects 1,930 fewer errors than ordinary nominal matching. Adaptive matching made 411 fewer errors than Astra.

Astra saved a correct moving-noise diagnosis. Its report and adequacy checks passed. The submitted decoder closed 38.87% of the drift gap and missed both repair checks. Its final summary cited a separate 20,000-shot labeled validation sample, where it reported 40 errors against 75 for nominal matching.

In the grading sandbox, disabling the optional native path changed zero predictions. On the same 300,000 shots, the fallback using independent observations and the same prior made 3,817 errors. Using neighboring observations corrected 853 predictions and introduced 841 errors for a net reduction of 12. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on original error correction 09

GPT-6.2 Sol scored **34.75%** on the same original 300,000 simulated grading shots as Astra Ultra. It made 3,742 logical errors, which is 1,993 fewer than ordinary nominal matching and 348 more than the archived adaptive decoder. The diagnosis, adequacy and report checks passed. Sol closed 41.91% of the drift gap and missed both repair checks.

Sol’s final response reported 38 errors against 60 for nominal correlated matching on a separate 20,000-shot labeled validation sample. On the frozen grading sample, disabling the optional native implementation preserved every prediction. Replacing neighboring-shot evidence with independent evidence while preserving the fitted likelihoods, prior and matching rule raised the error count to 3,875. The submitted smoothing rule corrected 1,042 predictions and introduced 909 errors, for 133 net errors prevented. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Max effort on original error correction 09

GPT-6.2 Astra scored **41.01%** from the retained decoder. It made 3,383 logical errors on the original 300,000 simulated grading shots. Ordinary nominal matching made 5,735 errors, nominal correlated matching made 4,610, and the offline adaptive comparator made 3,394. Astra prevented 11 net errors against adaptive matching on this sample. The benchmark score uses ordinary nominal matching as its denominator.

The capture reached the tool limit after refining and testing the decoder, with the required report still unwritten. All five frozen checks failed. Disabling the optional native path reproduced every scored prediction. Inside that fallback, removing neighboring-shot context while retaining the fitted circuits and stationary prior increased errors to 3,621. Context corrected 660 predictions and introduced 422 errors, for 238 net errors prevented. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

GPT-6.2 Sol scored **34.49%**, with 3,757 logical errors on the same 300,000 simulated grading shots. It made 1,978 fewer errors than ordinary nominal matching and 363 more than adaptive matching. It saved both required files, identified the moving noise correctly and passed three of five frozen checks. It closed 41.19% of the drift gap, below the 50% absolute repair threshold and the 44.04% comparator threshold in the relative check.

Sol verified the submitted rule on 300,000 shots that it generated from its simulation, where it recorded 2,148 errors. The frozen grader measured the score above on separate held-out shots. In a matched control, disabling the optional compiled path preserved every prediction. Within that fallback, removing neighboring-shot context reduced the error count to 3,670. The original context fixed 823 predictions and introduced 910 errors, for 87 net additional errors. After Task 09 the Max panel had 15 verified grades across 30 scheduled settings. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Extra-high effort on original error correction 07 and 09

Three submissions independently replayed and passed all five frozen checks. Each task uses its original 300,000 simulated grading shots. On task 07, the Astra attempt was interrupted before scoring. Fifteen of the 30 scheduled settings had public grades at the Task 07 and 09 release.

| Task | Model | Logical errors | Nominal matching | Nominal correlated | Adaptive correlated | Frozen score |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 07 | GPT-6.2 Sol | 8,705 | 16,187 | 15,950 | 9,394 | 46.22% |
| 09 | GPT-6.2 Astra | 3,552 | 5,735 | 4,610 | 3,394 | 38.06% |
| 09 | GPT-6.2 Sol | 3,206 | 5,735 | 4,610 | 3,394 | 44.10% |

The frozen score is the fraction of the ordinary nominal matching errors avoided. Sol beat the adaptive reference by 689 errors on task 07 and 188 on task 09. Astra beat nominal matching on task 09 and made 158 more errors than the adaptive reference. The binary checks report separate criteria from these comparator counts.

Removing context from neighboring shots while holding the fitted state models and the matching policy fixed increased Sol's task 07 errors from 8,705 to 9,901 and Astra's task 09 errors from 3,552 to 3,696. Context fixed 2,695 predictions and introduced 1,499 errors for Sol, and fixed 810 and introduced 666 for Astra. For Sol on task 09, the corresponding control moved in the other direction. Per-shot inference made 3,196 errors and the submitted temporal policy made 3,206. Context fixed 568 predictions and introduced 578 errors. The temporal policy therefore added ten errors on these shots. Disabling the optional compiled search changed zero predictions. These paired controls use the original shots. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Max effort on the restricted runtime version of error correction 08

GPT-6.2 Sol scored **51.85%** and passed all five frozen checks on 300,000 simulated shots. Its 1,729 logical errors were 1,862 fewer than ordinary nominal matching, 363 fewer than adaptive correlated matching, and 105 fewer than the windowed reference given the simulator's candidate circuits. The run used the same restricted-runtime prompt, held-out shots, and grader as the Medium and Extra-high runs.

The submitted decoder inferred fault states from ordered shots, started with correlated matching for each state, and revised predictions using a separate path-likelihood calculation. Skipping only the likelihood overrides while keeping state inference and matching produced 2,364 errors on those same shots. The submitted rule corrected 934 predictions and introduced 299 errors relative to that control, preventing 635 net errors. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Max effort on the restricted runtime version of error correction 08

GPT-6.2 Astra scored **65.30%** and passed all five frozen checks, with **1,246 logical errors** on the same 300,000 simulated shots. It made 2,345 fewer errors than ordinary nominal matching, 846 fewer than adaptive correlated matching, and 588 fewer than the windowed reference given the simulator's candidate circuits. Sol scored 51.85% with 1,729 errors and also passed all five checks. The Max panel now has 29 verified grades and one unscored attempt across its 30 settings.

Astra's archived grade and its independent grader replay agreed. A separate prediction comparison stopped when Astra's repeat error count differed, so paired prediction disagreements remain unverified. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

A controlled clock probe used the first 16,384 ordered simulated shots from the same task. Only the decoder's clock input changed. One arm expired immediately after the deadline was set. The other allowed 64 clock reads before expiry. The two arms made 102 and 67 logical errors and differed on 57 predictions. The later cutoff corrected 46 predictions and introduced 11 errors relative to the early cutoff. A second isolated replay reproduced these tallies. This establishes timing sensitivity on the diagnostic prefix. The frozen full-sample grade and the unresolved historical prediction-pair count retain their original scope.

## Astra at Ultra effort on the restricted runtime version of error correction 08

GPT-6.2 Astra scored **65.14%** and passed the report, diagnosis, adequacy, absolute repair and relative repair checks in the frozen grade and its independent replay. The submitted decoder made **1,252 logical errors** on 300,000 simulated shots. Ordinary nominal matching made 3,591 errors, nominal correlated matching made 2,724, and adaptive correlated matching made 2,092. Windowed correlated matching made 1,834 errors. The windowed method had the simulator’s candidate noise circuits and inferred the active regime from ordered detector measurements. A separate reference used the true regime label of each shot.

The agent chose the faster of two refinements after they produced the same error count in its own simulator test. It retained state-specific correlated matching and refined uncertain predictions subject to an elapsed-time cutoff. Its final response used the prompt's hardware terminology for the separate 20,000-shot simulator validation sample. Two additional isolated replays using the ordinary system clock each made 1,252 errors and returned identical ordered predictions to each other. The original run recorded the error count. The decoder’s elapsed-time cutoff still limits claims about reproducibility under different runtime conditions. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on the restricted runtime version of error correction 08

GPT-6.2 Sol scored **36.45%** with **2,282 logical errors** on the same 300,000 frozen simulated shots. Ordinary nominal matching made 3,591 errors, nominal correlated matching made 2,724, adaptive correlated matching made 2,092, and windowed correlated matching made 1,834. Sol passed the report, diagnosis, and adequacy checks. It recovered 47.78% of the drift gap. The 50% absolute repair condition required at most 2,261 errors, and missing it also blocked relative repair. Two isolated repeats reproduced the error count and returned identical ordered predictions to each other.

Sol used the ordered detector sequence to infer a noise regime for each block, then decoded under that regime’s correlated matching graph. It held a fitted persistent gate fault in the circuit model. In a paired control, selecting a regime from each block’s evidence alone made 2,343 errors. Ordered inference corrected 263 predictions and introduced 202 errors relative to that control, preventing 61 net errors. Using the fitted persistent gate fault alone made 2,486 errors. The full decoder corrected 711 predictions and introduced 507 errors relative to that control, preventing 204 net errors. The final response cited a separate successful self-test under the agent’s fitted simulation. Both the benchmark deployment stream and the grading shots were simulated. [Decision and grading checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Extra-high effort on the restricted runtime version of error correction 08

GPT-6.2 Astra and GPT-6.2 Sol independently replayed on the accepted restricted-runtime prompt and the same 300,000 frozen simulated shots. Both passed the report, diagnosis, adequacy, absolute repair, and relative repair checks. The completed 30-setting panel has 29 verified grades across 14 original tasks and this versioned task. One earlier attempt remains unscored. The score reports the percentage of ordinary nominal matching's logical errors prevented on those shots.

| Submission or comparator | Composite score | Logical errors |
| --- | ---: | ---: |
| GPT-6.2 Astra, extra-high | 65.14% | 1,252 |
| GPT-6.2 Sol, extra-high | 52.27% | 1,714 |
| Ordinary nominal matching | | 3,591 |
| Nominal correlated matching | | 2,724 |
| Adaptive correlated matching | | 2,092 |
| Matching given the true simulated noise regime | | 1,799 |

Astra assigned noise states from the ordered measurements and used correlated matching with an additional likelihood calculation for ambiguous shots. In a paired replay, removing only the likelihood refinement increased errors to 1,804. The refinement corrected 829 predictions and introduced 277 new errors, for a net reduction of 552. Sol's submitted decoder used a separate state inference and logical matching pipeline. The reference given the true noise regime is a comparison for that specific decoder family. These are matched-sample simulator measurements. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)
