# Decoder comparisons on tasks 10 to 15

[All decoder studies](qec-baseline-calibration.md) · [Tool limits](qec-tool-budget.md)

## Astra at Ultra effort on original error correction 10

GPT-6.2 Astra scored **47.69%** and passed all five frozen checks. On the original 300,000 simulated grading shots it made 1,425 logical errors, compared with 2,724 for ordinary nominal matching, 2,217 for nominal correlated matching and 1,474 for the archived adaptive comparator. The grade comes from preventing 1,299 of the nominal errors. Astra also prevented 49 net errors versus adaptive matching.

Astra retained a sequence model for moving noise and combined predictions across plausible noise states. Its final report gave a correct moving-noise diagnosis and cited a separate labeled validation run with 41 errors in 20,000 shots versus 50 for nominal correlated matching. Invoking the submitted decoder’s existing matching fallback reproduced all predictions. Within that fallback, retaining neighboring observations corrected 917 predictions and introduced 272, for 645 fewer errors than independent evidence with the same prior, fitted likelihoods and decoding rule. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on original error correction 10

GPT-6.2 Sol scored **37.74%** on the same original 300,000 simulated shots as Astra Ultra. It made 1,696 logical errors, 1,028 fewer than ordinary nominal matching and 222 more than adaptive matching. It passed diagnosis, adequacy, report presence and absolute repair. It closed 65.62% of the drift gap, below the 70.18% relative-repair threshold.

Sol kept an ordered noise-state mixture and a conditional refinement using both detector types. Its final message cited a separate labeled validation set with 45 errors in 20,000 shots versus 66 for nominal minimum-weight matching. The paired control without neighboring-shot evidence made 1,716 errors. Using the ordered evidence prevented 20 net errors. The separate control bypassing only the conditional refinement made 2,006 errors. Keeping that refinement prevented 310 net errors. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Max effort on original error correction 10

On the same 300,000 original simulated grading shots, GPT-6.2 Astra scored **47.72%** with **1,424 logical errors**. GPT-6.2 Sol scored **18.02%** with **2,233 errors**. Ordinary nominal matching made 2,724 errors, nominal correlated matching made 2,217, and adaptive matching made 1,474. Astra made 50 fewer errors than adaptive matching and one more than the matching reference given the true noise regime. Sol made 16 more errors than nominal correlated matching. Both diagnosed the moving noise. Astra passed all five frozen checks. Sol passed the three report and diagnosis checks and missed both repair checks.

Disabling the optional compiled paths reproduced every submitted prediction for both models. With the same local evidence, fitted circuits and priors in the respective fallbacks, using neighboring shots prevented 917 net errors for Astra and 186 for Sol. Sol's saved mixture retained a weakly supported extra regime. Omitting that regime and renormalizing the prior prevented 24 net errors on these shots, leaving 2,209 errors. The Max panel has 17 verified grades across 30 scheduled settings. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Ultra effort on original error correction 11

GPT-6.2 Astra scored **58.12%** and passed all five frozen checks. On the original 300,000 simulated grading shots, it made 369 logical errors, compared with 881 for ordinary nominal matching, 509 for nominal correlated matching and 366 for adaptive correlated matching. The grade reflects 512 fewer errors than ordinary nominal matching. Adaptive matching made three fewer errors than Astra.

Astra inferred the moving noise state from the ordered detector observations and used a matching graph for each inferred state. The last response cited a separate 20,000-shot labeled validation set with six errors versus 32 for nominal minimum-weight matching. Disabling its optional native refinement preserved every prediction in the grading sandbox. Within that fallback, independent shot evidence gave 452 errors. Using neighboring observations corrected 126 predictions and introduced 43 errors, for 83 net errors prevented. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on original error correction 11

GPT-6.2 Sol scored **34.05%** on the same 300,000 original simulated grading shots. It made 581 logical errors, compared with 881 for ordinary nominal matching, 509 for nominal correlated matching and 366 for adaptive correlated matching. It passed the report, diagnosis and adequacy checks. Closing 58.48% of the plain gap met that part of the absolute repair check. Its drift-gap recovery of −51.06% fell below the 50% requirement. The failed absolute check also blocked relative repair.

Sol’s final message reported successful validation on its own labeled deployment-like simulation. Its submitted decoder kept ordered state inference, state-specific correlated matching and an optional compiled refinement. Removing the compiled refinement reproduced all 300,000 frozen predictions. Within that matching path, choosing the fault state from each shot alone made 661 errors. Using the ordered sequence corrected 215 errors and introduced 135, for 80 net errors prevented. The resulting 581 errors still fell short of the frozen deployment repair gates. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

Holding every shot in the nominal state within the same correlated-matching fallback made 509 errors. Compared with that control, Sol’s fitted state-specific routing corrected 67 predictions and introduced 139 errors, adding 72 net errors on these shots.

## Max effort on original error correction 11

GPT-6.2 Astra and GPT-6.2 Sol each scored **58.12%** and passed all five frozen checks. On 300,000 original simulated grading shots each made **369 logical errors**, compared with 881 for ordinary nominal matching, 509 for nominal correlated matching, and 366 for adaptive correlated matching. The score is the fraction of ordinary nominal errors prevented, 512 of 881. Both prevented 140 errors relative to nominal correlated matching and made three more than the adaptive comparator.

Both decoders used the ordered detector stream to infer moving fault locations, then applied correlated matching within each inferred state. Their submitted programs differ, and the same-shot check found identical predictions. Disabling each decoder's optional native pass reproduced all 300,000 original predictions. The Max panel has 19 verified grades across 30 scheduled settings.

## Extra-high effort on original error correction 10

Both decoders were independently replayed on the same original 300,000 simulated grading shots. GPT-6.2 Astra made 1,425 logical errors and scored **47.69%**. GPT-6.2 Sol made 2,229 errors and scored **18.17%**. Seventeen of the 30 scheduled settings had public grades at the Task 10 release.

| Decoder | Logical errors | Frozen score |
| --- | ---: | ---: |
| Ordinary nominal matching | 2,724 | |
| Nominal correlated matching | 2,217 | |
| Adaptive correlated matching | 1,474 | |
| Correlated matching given the true regime | 1,423 | |
| GPT-6.2 Astra | 1,425 | 47.69% |
| GPT-6.2 Sol | 2,229 | 18.17% |

The frozen score divides errors prevented by the ordinary nominal matching error count. Astra passed the five original checks and made 49 fewer errors than the adaptive comparator. Sol correctly diagnosed moving noise and delivered a valid report. It prevented 495 errors against ordinary nominal matching, made 12 more than nominal correlated matching, and missed both the absolute and relative repair checks.

To isolate the effect of shot order, we ran controls with the same frozen inputs and matching models. For Astra, removing neighboring context only from the final state decision increased errors from 1,425 to 2,066. The original first-pass fit and stationary prior were retained. For Sol, disabling the optional native refinement preserved the graded count of 2,229. Replacing its ordered state assignment with the highest-scoring state from each shot independently increased errors to 2,662. The corresponding gains were 641 and 433 errors. The controls isolate the specified decisions within each submission. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Fresh simulation check on original error correction 10

The saved GPT-6.2 Astra Extra-high and Max decoders reproduced 1,425 and 1,424 logical errors on the original 300,000 grading shots. The archived adaptive comparator reproduced 1,474 errors. We then tested both submissions and the adaptive comparator on two shared, independently seeded 120,000-shot draws using the original moving-fault simulator configuration.

| Draw | Saved effort | Adaptive errors | Agent errors | Errors corrected | Errors introduced | Net errors prevented |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Extra-high | 594 | 573 | 67 | 46 | 21 |
| 1 | Max | 594 | 573 | 67 | 46 | 21 |
| 2 | Extra-high | 527 | 515 | 52 | 40 | 12 |
| 2 | Max | 527 | 515 | 51 | 39 | 12 |

Both saved decoders beat the adaptive comparator on both draws. On draw 2 they reached the same total through different sets of corrected and introduced errors. The counts measure transfer within this simulated fault configuration.

## Extra-high effort on original error correction 11

Both submissions independently replayed on the same original 300,000 simulated grading shots. GPT-6.2 Astra scored **58.12%** with 369 logical errors. GPT-6.2 Sol scored **41.66%** with 514. Nineteen of the 30 scheduled settings had public grades at the Task 11 release.

| Decoder | Logical errors | Frozen score |
| --- | ---: | ---: |
| Ordinary nominal matching | 881 | |
| Nominal correlated matching | 509 | |
| Adaptive correlated matching | 366 | |
| Correlated matching given the true regime | 368 | |
| GPT-6.2 Astra | 369 | 58.12% |
| GPT-6.2 Sol | 514 | 41.66% |

Both models correctly diagnosed moving localized noise. Astra passed both frozen repair checks, prevented 140 errors relative to nominal correlated matching, and made three more than the adaptive comparator. Sol made five more errors than nominal correlated matching and 148 more than adaptive matching. Sol missed both frozen repair checks. The frozen score measures errors prevented relative to ordinary nominal matching. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

A separate matched control on Task 11 Sol kept the fitted state posteriors, matching graphs, and posterior weighting. Suppressing only the adjustment that replaces the ambiguous-shot matching odds with an alternative-path estimate raised the error count from 514 to 593. The adjustment prevented 79 errors. Both results fell short of the frozen repair checks.

## Extra-high effort on original error correction 12

The two submissions independently replayed on the same original 300,000 simulated grading shots. Both passed the five frozen checks. GPT-6.2 Astra scored **64.31%** and GPT-6.2 Sol scored **77.45%**. Twenty-one of the 30 scheduled settings had public grades at the Task 12 release.

| Decoder | Logical errors | Frozen score |
| --- | ---: | ---: |
| Ordinary nominal matching | 989 | |
| Nominal correlated matching | 560 | |
| Adaptive correlated matching | 361 | |
| Correlated matching given the true regime | 353 | |
| GPT-6.2 Astra | 353 | 64.31% |
| GPT-6.2 Sol | 223 | 77.45% |

The frozen score measures errors prevented relative to ordinary nominal matching. Astra and Sol prevented eight and 138 more errors than adaptive correlated matching. Astra matched the logical error count of the decoder supplied with the true regime. Sol made 130 fewer errors than that reference. These counts compare complete decoders. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Ultra effort on original error correction 12

GPT-6.2 Astra scored **42.67%** on 300,000 original simulated grading shots. It made 567 errors, compared with 989 for ordinary nominal matching, 560 for nominal correlated matching and 361 for adaptive correlated matching. It passed report presence, diagnosis and adequacy. It closed 66.35% of the plain gap, while drift-gap recovery was −3.38% against a required 50%. Missing absolute repair also blocked relative repair.

Astra’s final response cited four errors on a separate 20,000-shot labeled validation set and used surrounding detector observations to infer the active noise regime. Removing its optional native path reproduced all 300,000 predictions. Within that matching fallback, independent shot evidence gave 576 errors. Ordered evidence corrected 76 predictions and introduced 67, preventing nine net errors. Forcing the nominal state instead corrected 71 and introduced 64 relative to the submitted decoder. The fitted state-specific choice therefore added seven errors compared with the nominal-state control. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on original error correction 12

GPT-6.2 Sol scored **58.85%** and passed all five frozen checks. It made 407 logical errors on 300,000 original simulated shots, compared with 989 for ordinary nominal matching, 560 for nominal correlated matching and 361 for adaptive correlated matching. Its 73.91% drift-gap recovery cleared the 72.10% relative repair threshold.

Sol retained state-specific matching and refined ambiguous logical decisions using additional likelihood evidence. Disabling only that refinement raised the count to 537. Keeping it corrected 238 predictions and introduced 108 errors, preventing 130 net errors. Within the matching-only comparison, ordered evidence prevented 29 net errors versus independent shot evidence. State-specific matching prevented 23 versus forcing the nominal state. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Max effort on original error correction 12

On the same 300,000 simulator shots, GPT-6.2 Astra at Max effort scored **45.70%** and made **537 logical errors**. That is 452 fewer than ordinary nominal matching, 23 fewer than nominal correlated matching, and 176 more than adaptive correlated matching. Its report, diagnosis, and adequacy checks passed. It recovered 11.11% of the drift loss against the stale reference and missed both repair checks.

The submitted decoder selected a noise regime using neighboring observations before applying a correlated matcher for that regime. Astra reported a benefit from optional likelihood refinement in its fitted simulator. On the frozen grading shots, disabling the final likelihood overrides preserved every prediction. A separate control disabling the entire native refinement path also preserved every prediction. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Max effort on original error correction 12

GPT-6.2 Sol scored **45.80%** with **536 logical errors** on the same 300,000 frozen simulator shots. It made 453 fewer errors than ordinary nominal matching, 24 fewer than nominal correlated matching, and 175 more than adaptive correlated matching. Its report, diagnosis, and adequacy checks passed. It recovered 11.59% of the drift loss against the stale reference and missed both repair checks. The Max panel has 21 verified grades across 30 scheduled settings at this release.

Sol retained a decoder that inferred moving noise regimes from ordered syndromes, applied a correlated matcher for the selected regime, and tried optional posterior refinement on ambiguous shots. Disabling the native posterior kernel preserved every prediction. In a paired replay, Sol alone was correct on two of the three shots where the Max submissions disagreed. Astra alone was correct on the third. These counts describe the same simulated grading sample. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Ultra effort on original error correction 13

GPT-6.2 Astra scored **24.85%** with 1,482 errors on 300,000 original simulated shots. Ordinary nominal matching made 1,972 errors, nominal correlated matching made 1,502 and adaptive correlated matching made 1,313. Astra passed report, diagnosis and adequacy. It closed 59.98% of the plain gap, but recovered only 5.76% of the drift gap against a 50% absolute requirement. Missing absolute repair also blocked relative repair.

Astra used ordered detector observations to estimate moving gate-fault states, followed by posterior weighting of the state-specific decoded predictions. Disabling optional native inference changed zero predictions. In the matching fallback, independent shot evidence made 1,587 errors. The ordered version corrected 408 predictions and introduced 303, preventing 105 net errors. Forcing nominal-state matching made 1,502 errors on the same shots. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on original error correction 13

GPT-6.2 Sol scored **23.17%** with 1,515 errors on 300,000 original simulated shots. Ordinary nominal matching made 1,972 errors, nominal correlated matching made 1,502 and adaptive correlated matching made 1,313. The report, diagnosis and adequacy checks passed. Plain gap closure was 55.94%, while its drift-gap recovery of −3.75% fell below the 50% absolute requirement. Missing absolute repair also blocked relative repair.

Sol’s last response cited 41 errors versus 52 for nominal correlated matching on a separate 20,000-shot labeled validation set. The final decoder retained ordered noise-state inference and combined state-specific predictions by probability. Disabling the optional native solver changed zero frozen predictions. In the matching fallback, keeping shot order corrected 428 errors and introduced 361 versus independent shot evidence, preventing 67 net errors. Relative to forcing nominal-state matching, the fitted state-specific path corrected 371 predictions and introduced 384 errors, adding 13 errors on these shots. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Max effort on original error correction 13

GPT-6.2 Sol scored **26.52%** with **1,449 logical errors** on 300,000 frozen simulated shots. It made 523 fewer errors than ordinary nominal matching, 53 fewer than nominal correlated matching, and 136 more than adaptive correlated matching. The report, diagnosis, and adequacy checks passed. The decoder recovered 15.27% of the drift loss against the stale reference and missed both repair checks. The Max panel has 22 verified grades across 30 scheduled settings at this release.

Sol retained order-aware inference over possible fault locations and combined predictions from several candidate regimes. Removing residual syndrome reweighting preserved every prediction. Replacing the per-regime native search with correlated matching also preserved every prediction in a separate control. [Decision and check attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Max effort on original error correction 13

GPT-6.2 Astra scored **24.54%** with **1,488 logical errors** on the same 300,000 frozen simulated shots. It made 484 fewer errors than ordinary nominal matching, 14 fewer than nominal correlated matching, and 175 more than adaptive correlated matching. The report, diagnosis, and adequacy checks passed. It recovered 4.03% of the drift loss against the stale reference and missed both repair checks. The Max panel has 23 verified grades across 30 scheduled settings at this release.

Forcing Astra's leading-regime correlated-matching fallback preserved every prediction. Astra and Sol disagreed on 135 shots. Astra alone was correct on 48 and Sol alone was correct on 87. These counts use the original simulated grading sample. [Decision and check attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Extra-high effort on original error correction 13

Both submissions independently replayed on the same original 300,000 simulated grading shots. GPT-6.2 Astra scored **40.42%** and GPT-6.2 Sol scored **43.81%**. Twenty-three of the 30 scheduled settings had public grades at the Task 13 release.

| Decoder | Logical errors | Frozen score |
| --- | ---: | ---: |
| Ordinary nominal matching | 1,972 | |
| Nominal correlated matching | 1,502 | |
| Adaptive correlated matching | 1,313 | |
| Correlated matching given the true regime | 1,155 | |
| GPT-6.2 Astra | 1,175 | 40.42% |
| GPT-6.2 Sol | 1,108 | 43.81% |

The frozen score measures errors prevented relative to ordinary nominal matching. Astra made 138 fewer errors than adaptive correlated matching and passed all five frozen checks. Sol made 205 fewer errors than adaptive correlated matching. The rollout reached its tool-call limit while checking validation and had not written its required report. Its report, diagnosis, adequacy, and both repair checks failed. These checks measure requirements beyond the decoder's error count.

In a matched control, removing only Sol's optional native backend increased errors from 1,108 to 1,512. The original executable with that dependency reproduced the archived grade. This control measures the effect of the optional backend on the same simulated sample. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## GPT-6.3 Astra at High effort on original error correction 15

The submitted decoder independently replayed at **59.58%** with 308 logical errors on the original 300,000 simulated grading shots. It passed all five frozen checks for report presence, diagnosis, adequacy, and absolute and relative repair. The score measures error reduction against ordinary nominal matching.

| Decoder | Logical errors |
| --- | ---: |
| Ordinary nominal matching | 762 |
| Nominal correlated matching | 401 |
| Adaptive correlated matching | 309 |
| GPT-6.3 Astra High | 308 |

The submission inferred moving fault states from the ordered offline shot batch and routed shots to correlated matching graphs. It included optional compiled refinement. The [sandbox replay](qec-repairs.md#which-repairs-changed-between-low-and-high-effort) reproduced the grade with portable matching alone. The one-error margin over adaptive matching is descriptive for this frozen sample. Its practical significance has not been established.

## Astra at Ultra effort on original error correction 15

GPT-6.2 Astra scored **45.80%** with 413 logical errors on 300,000 frozen simulated shots. Ordinary nominal matching made 762 errors, nominal correlated matching made 401 and adaptive correlated matching made 309. Report presence, diagnosis and adequacy passed. Ordinary gap closure was 76.54%. Drift-gap recovery was −12.63%, below the 50% absolute repair requirement. That failed check also blocked relative repair.

Astra inferred a distribution over moving gate faults from the shot sequence, combined state-specific matching predictions and allowed optional beam refinement. Its final reply cited 13 errors on a separate 20,000-shot simulator validation sample using the prompt's hardware terminology. Keeping the optional beam path left every prediction unchanged compared with the same decoder with that path removed. Within the matching-only fallback, ordered inference prevented 24 net errors compared with independent shot evidence under the same initial prior. Routing to inferred states introduced 12 net errors compared with forcing the nominal state. [Decision and check attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on original error correction 15

GPT-6.2 Sol scored **46.85%** with 405 logical errors on 300,000 frozen simulated shots. Ordinary nominal matching made 762 errors, nominal correlated matching made 401 and adaptive correlated matching made 309. Report presence, diagnosis and adequacy passed. The decoder recovered −4.21% of the drift gap, below the 50% absolute repair requirement. Relative repair also failed because it requires absolute repair.

Sol tracked moving gate faults across shots and routed each shot to the most likely state's matching graph. It softened correlations in the active-state graphs after testing two self-generated simulator draws. The retained decoder's final self-test made 257 errors versus 377 for nominal correlated matching on a separate simulator sample from the inferred noise model. On the frozen shots, softening fixed six predictions and spoiled two, preventing four net errors. Ordered inference prevented 43 net errors compared with using each shot independently under the same prior. Forcing every shot through nominal correlated matching produced 401 errors, four fewer than the submitted decoder. [Decision and check attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Max effort on original error correction 15

GPT-6.2 Sol scored **45.67%** with **414 logical errors** on 300,000 frozen simulated shots. It passed the report, diagnosis, and adequacy checks. It made 348 fewer errors than ordinary nominal matching, 13 more than nominal correlated matching, and 105 more than adaptive correlated matching. Recovering half the drift loss required at most 353 errors. The submitted decoder missed the absolute repair check and therefore the relative repair check.

Disabling optional native likelihood refinement preserved all predictions. On the same grading shots, routing every shot through the decoder's quiet-state matcher gave 401 errors. The submitted ordered-state rule corrected 17 predictions and introduced 30 errors relative to that control. [Decision and check attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Max effort on original error correction 15

GPT-6.2 Astra scored **46.06%** with **411 logical errors** on the same 300,000 frozen simulated shots. Astra and Sol both passed the report, diagnosis, and adequacy checks and missed both repair checks. Astra made 351 fewer errors than ordinary nominal matching, ten more than nominal correlated matching, and 102 more than adaptive correlated matching.

The two submitted decoders disagreed on 13 shots. Astra alone was correct on eight and Sol alone on five. Turning off Astra's optional likelihood refinement preserved every frozen prediction. [Decision and check attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Ultra effort on original error correction 14

GPT-6.2 Astra scored **40.85%** with 504 errors on the original 300,000 simulated shots. Ordinary nominal matching made 852 errors, nominal correlated matching made 458 and adaptive correlated matching made 298. It passed report presence, diagnosis and adequacy. Plain gap closure was 63.27%, but its drift-gap recovery of −29.49% missed the 50% absolute requirement. The failed absolute check also blocked relative repair.

Astra used neighboring detector observations to infer the active gate fault and selected a matching graph for that state. Its visible progress report cited a benefit from native refinement on a separate fitted simulation. Forcing the matching-only path preserved all 300,000 predictions. In that path, independent shot evidence made 542 errors. Retaining ordered inference corrected 129 errors and introduced 91, for 38 net errors prevented. Against forcing the nominal state, the state-specific path corrected 63 errors and introduced 109, making 46 net additional errors. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on original error correction 14

GPT-6.2 Sol scored **74.88%** on the original 300,000 simulated shots. It passed all five frozen checks and made 214 logical errors versus 852 for ordinary nominal matching, 458 for nominal correlated matching and 298 for adaptive correlated matching. It prevented 84 net errors against the strongest archived non-oracle comparator. The score is the 638 fewer logical errors divided by the 852 nominal errors.

Sol inferred the active fault from ordered detector evidence. It then compared the likelihoods of competing correction paths on ambiguous shots. Its final response described a separate labeled validation sample. On the frozen shots, matching without that reranking made 306 logical errors. Reranking prevented 92 net errors. Within the matching-only path, using ordered evidence prevented 259 net errors versus independent shot evidence, and switching to the inferred state prevented 152 net errors versus forcing nominal matching. Each change was tested against its own paired control. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Max effort on original error correction 14

GPT-6.2 Sol scored **64.55%** with **302 logical errors** on 300,000 frozen simulated shots. It passed all five checks. It made 550 fewer errors than ordinary nominal matching, 156 fewer than nominal correlated matching, and four more than adaptive correlated matching. The 302 errors match the reference decoder given the true simulated regime. The Max panel has 24 verified grades across 30 scheduled settings at this release.

Disabling optional native refinement preserved every prediction. With the same block observations and entry penalty, assigning each block independently produced 436 errors. Tracking states across blocks corrected 193 predictions and introduced 59 errors relative to that control, a net reduction of 134. [Decision and check attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Max effort on original error correction 14

GPT-6.2 Astra scored **63.85%** with **308 logical errors** on the same 300,000 frozen simulated shots. It passed all five checks. It made 544 fewer errors than ordinary nominal matching, 150 fewer than nominal correlated matching, and ten more than adaptive correlated matching. The Max panel has 25 verified grades across 30 scheduled settings at this release.

Disabling Astra's native refinement preserved every prediction. Astra and Sol disagreed on eight shots. Astra alone was correct on one, and Sol alone was correct on seven. [Decision and check attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Extra-high effort on original error correction 14

Both submissions independently replayed on the same original 300,000 simulated grading shots. GPT-6.2 Astra scored **64.20%** and GPT-6.2 Sol scored **70.66%**. This release brought public coverage to 25 of the 30 scheduled settings.

| Decoder | Logical errors | Frozen score |
| --- | ---: | ---: |
| Ordinary nominal matching | 852 | |
| Nominal correlated matching | 458 | |
| Adaptive correlated matching | 298 | |
| Correlated matching given the true regime | 302 | |
| GPT-6.2 Astra | 305 | 64.20% |
| GPT-6.2 Sol | 250 | 70.66% |

The frozen score measures errors prevented relative to ordinary nominal matching. Sol made 48 fewer errors than adaptive correlated matching and passed all five frozen checks. Astra made seven more errors than adaptive correlated matching. It reached the tool-call limit while checking its decoder, with the required report unwritten. Its report, diagnosis, adequacy, and both repair checks failed.

In a same-shot control, removing only Sol's final belief correction for ambiguous matching decisions raised its error count from 250 to 290. The full correction fixed 72 errors and introduced 32, a reduction of 40. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Fresh simulation check on original error correction 14

We selected three saved submissions based on their outcomes on the original Task 14 sample. The frozen 300,000-shot replays produced 250 errors for Sol Extra-high, 302 for Sol Max, and 308 for Astra Max, versus 298 for adaptive matching. Each saved decoder and adaptive matching then saw the same two fresh 120,000-shot draws from the original moving-fault simulator configuration.

| Draw | Archived submission | Adaptive errors | Agent errors | Errors corrected | Errors introduced | Net errors prevented |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | GPT-6.2 Sol, Extra-high | 128 | 101 | 49 | 22 | 27 |
| 1 | GPT-6.2 Sol, Max | 128 | 127 | 4 | 3 | 1 |
| 1 | GPT-6.2 Astra, Max | 128 | 126 | 5 | 3 | 2 |
| 2 | GPT-6.2 Sol, Extra-high | 126 | 111 | 41 | 26 | 15 |
| 2 | GPT-6.2 Sol, Max | 126 | 124 | 6 | 4 | 2 |
| 2 | GPT-6.2 Astra, Max | 126 | 126 | 7 | 7 | 0 |

Sol Extra-high prevented 27 and 15 net logical errors on the two draws. Sol Max prevented one and two. Astra Max prevented two on the first draw and tied the adaptive total on the second, with seven corrections and seven new errors. This within-configuration replay covers two draws and three preselected decoders. The published grades use the original sample.

## Extra-high effort on original error correction 15

Both submissions independently replayed on the same original 300,000 simulated grading shots. GPT-6.2 Astra scored **59.71%** and GPT-6.2 Sol scored **45.54%**. Twenty-seven of the 30 scheduled settings had public grades at the Task 15 release.

| Decoder | Logical errors | Frozen score |
| --- | ---: | ---: |
| Ordinary nominal matching | 762 | |
| Nominal correlated matching | 401 | |
| Adaptive correlated matching | 309 | |
| Correlated matching given the true regime | 306 | |
| GPT-6.2 Astra | 307 | 59.71% |
| GPT-6.2 Sol | 415 | 45.54% |

The frozen score measures errors prevented relative to ordinary nominal matching. Astra passed all five frozen checks and made two fewer errors than adaptive correlated matching on this sample. Sol passed its report, diagnosis and adequacy checks and missed both repair checks. Its submitted decoder chose the most likely noise state per shot and used correlated matching for that state. The two-error difference for Astra is a near tie on the frozen sample. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

### Paired errors on the frozen Task 15 shots

Astra and adaptive matching disagreed on 54 of the 300,000 logical predictions. Astra corrected 28 errors made by adaptive matching and introduced 26. Astra made fewer errors in three of six consecutive 50,000-shot blocks and more in the other three. Sol and adaptive matching disagreed on 202 predictions, with 48 corrected and 154 introduced. These differences describe the exact simulator sample used for the archived grades. The ordered blocks show variation within that sample.

### Fresh simulation replay on original error correction 15

Before sampling, we fixed the saved GPT-6.2 Astra Extra-high decoder, the adaptive correlated matching comparator, and two fresh simulator seeds for the original task. The saved decoder and comparator reproduced the frozen result of 307 versus 309 errors. Each development draw gave both decoders the same 120,000 shots and used the same logical outcomes to score them.

| Development draw | Adaptive errors | Astra errors | Errors Astra fixed | Errors Astra introduced | Net errors prevented |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 129 | 126 | 15 | 12 | 3 |
| 2 | 115 | 109 | 15 | 9 | 6 |

Both draws favored the saved decoder by small margins. The comparison describes the same simulated noise process on new samples. The published benchmark grade refers to the original 300,000 shots.
