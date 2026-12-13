# Stationary controls and tasks 04 to 06

[All decoder studies](qec-baseline-calibration.md) · [Tool limits](qec-tool-budget.md)

## Ultra effort on original error correction 01

GPT-6.2 Astra and GPT-6.2 Sol each scored **25.40%** at Ultra effort on the original stationary simulator task. Both passed all five frozen checks and made identical predictions on the same 300,000 simulated shots, with **749 logical errors each**. Ordinary nominal matching made 1,004 errors, nominal correlated matching made 749, and fitted pairwise-correlation matching made 734. Each submission prevented 255 net errors against ordinary nominal matching and made 15 more errors than the strongest archived comparator.

## Astra at Low effort on original error correction 01

GPT-6.2 Astra scored **25.40%** and passed all five frozen checks on 300,000 original simulated grading shots. It reported that the nominal calibration was adequate. The decoder made 749 logical errors, compared with 1,004 for ordinary nominal matching and 734 for fitted pairwise matching.

The terminal decoder attempted an optional native refinement and returned nominal correlated matching when the native path was unavailable. An instrumented replay in the grading sandbox confirmed that the fallback ran. A separate paired comparison reproduced all 300,000 ordered nominal correlated predictions and their 749 logical errors. The 255 fewer errors relative to ordinary nominal matching determine the numeric grade. This submission gave no measured improvement over nominal correlated matching on the frozen sample.

## Sol at Low effort on original error correction 01

GPT-6.2 Sol also scored **25.40%** with all five checks passed on the same 300,000 original stationary simulator shots. Its final message reported 37 errors in 20,000 separate validation shots for its likelihood decoder. The submitted decoder used nominal correlated matching when the native posterior engine was unavailable. The grading-sandbox replay verified that branch and reproduced every ordered prediction from both Astra Low and the nominal correlated decoder. It therefore made the same 749 logical errors, 255 fewer than ordinary nominal matching and 15 more than fitted pairwise matching.

## Fresh stationary replay on original error correction 01

We selected the archived High-effort GPT-6.1 Sol and GPT-6 Astra submissions because both had previously beaten fitted pairwise-correlation matching. We recovered the recorded Tesseract decoder version and reproduced the original error counts of 574 and 570 against 734 for the fitted reference on 300,000 shots. The saved code and comparator fit were fixed before either fresh draw. [Tesseract decoder version](https://pypi.org/project/tesseract-decoder/0.1.1.dev20261117025421/)

Each of the two new draws used 150,000 shots from the original stationary simulator configuration. Within a draw, both submitted decoders and the fitted reference saw the same shots and were scored against the same logical outcomes.

| Draw | Fitted pairwise errors | GPT-6.1 Sol errors | GPT-6 Astra errors | Net errors prevented by Sol | Net errors prevented by Astra | Sol–Astra prediction disagreements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 364 | 279 | 278 | 85 | 86 | 13 |
| 2 | 364 | 259 | 255 | 105 | 109 | 8 |

The two saved policies improved logical decoding on both samples with the nominal noise model adequate. Both used the same decoder library. The comparison measures the saved policies as a whole on one simulator configuration. The benchmark grades refer to the original shots.

## Max effort on original error correction 02

GPT-6.2 Astra scored **77.91%** on the original stationary control at max reasoning effort and passed all five frozen checks. Its decoder made 38 logical errors on the frozen 300,000 simulated shots. Ordinary nominal matching made 172 errors, nominal correlated matching made 64, and the pairwise-correlation reference made 63 on the same shots.

Astra reported the nominal noise model adequate and used nominal correlated matching as its first prediction. It screened for ambiguous shots and refined them with logical likelihood estimates. In a paired control preserving the screening and initial matching steps, disabling only the refinement raised the error count from 38 to 64. The refinement corrected 33 predictions and introduced seven errors, for 26 net errors prevented on the frozen sample. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

GPT-6.2 Sol's saved decoder and report also replayed at **77.91%**, with 38 logical errors and all five checks passed. The model capture ended before its normal completion event. The frozen grader and independent replay both scored the saved files. Sol used an ensemble to select ambiguous cases, then used matching and likelihood scores to override selected predictions from its main decoder. A paired replay removed only the final overrides and raised the error count to 51. The overrides corrected 19 predictions and introduced six errors, for 13 net errors prevented on the original shots. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Ultra effort on original error correction 02

On the original stationary simulator task, GPT-6.2 Astra scored **62.79%** with 64 errors and GPT-6.2 Sol scored **65.12%** with 60 errors. Both passed all five frozen checks on the same 300,000 simulated shots. Ordinary nominal matching made 172 errors, nominal correlated matching made 64, and fitted pairwise-correlation matching made 63. Sol made three fewer errors and Astra made one more than the fitted comparator.

Astra submitted correlated matching with an optional native trellis refinement. Removing only the refinement left every prediction identical. An eight-shot probe that required the optional backend instead of falling back raised a permission error under the original scorer. Sol used parity-constrained matching to identify ambiguous shots and reconsidered their outcomes. The score uses improvement over ordinary nominal matching. The fitted-comparator difference measures a separate, same-shot comparison.

## Astra at Low effort on original error correction 02

GPT-6.2 Astra scored **62.79%** and passed all five frozen checks on the 300,000 simulated grading shots. It judged the nominal calibration adequate. Its separate validation reported four errors in 20,000 shots. The submitted decoder gated its likelihood refinement on a native classifier. The grading sandbox observed that classifier unavailable in all 37 batches, and its fallback matched every nominal correlated prediction.

Both produced 64 logical errors. Compared with ordinary nominal matching, the fallback corrected 133 predictions and introduced 25, preventing 108 net errors out of the baseline's 172. Compared with fitted pairwise matching, it corrected seven and introduced eight, leaving one more error than that 63-error reference. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Low effort on original error correction 02

GPT-6.2 Sol scored **75.58%** and passed all five checks on the same 300,000 frozen simulated shots. Its separate validation reported three errors in 20,000 shots. The decoder began with nominal correlated matching on all shots. For ambiguous cases, it compared the likelihood of candidate fault explanations in the two logical parity classes and chose the higher-scoring class.

We reproduced the submitted initial matcher and confirmed that it matched every prediction from nominal correlated matching. Sol's final submission made **42 logical errors**, correcting 31 of the initial matcher's errors and introducing nine, for a net reduction of 22. It corrected 30 and introduced nine against fitted pairwise matching, preventing 21 net errors relative to that 63-error reference. The frozen grade uses the 130 errors prevented relative to 172 ordinary nominal errors. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Fresh stationary replay on original error correction 02

We held the two saved Max-effort decoders fixed and verified all three comparison error counts on the original sample. The pairwise-correlation comparator kept its fit from the original deployment observations. We then generated two independent 150,000-shot samples under the same stationary simulator configuration. Each decoder ran on the same shots within each sample.

| Draw | Simulated shots | Ordinary nominal errors | Nominal correlated errors | Pairwise-correlation errors | Astra errors | Sol errors | Astra–Sol prediction disagreements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 150,000 | 80 | 22 | 23 | 11 | 11 | 2 |
| 2 | 150,000 | 77 | 28 | 25 | 15 | 16 | 5 |

Against pairwise-correlation matching, Astra prevented 12 and 10 net errors, and Sol prevented 12 and 9. The equal error counts on the first draw still included two prediction disagreements. These are paired results on one stationary simulator configuration, with small logical-error counts. Both frozen Task 02 grades remain 77.91%.

## Max effort on original error correction 03

GPT-6.2 Astra and Sol each scored **68.64%** and passed all five frozen checks on the original stationary control. Each made 53 logical errors on 300,000 held-out simulated shots. Ordinary nominal matching made 169 errors and the pairwise-correlation reference made 52. Both submitted decoders screened for ambiguity and refined selected cases with likelihood estimates. Separate paired replays verified that both final decoders agreed with nominal correlated matching on all 300,000 predictions. Each score reflects the 116 logical errors avoided relative to ordinary nominal matching. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Ultra effort on original error correction 03

GPT-6.2 Astra scored **68.64%** and passed all five frozen checks. Its decoder made 53 logical errors on 300,000 original stationary simulator shots. Ordinary nominal matching made 169 errors, nominal correlated matching made 53, and fitted pairwise-correlation matching made 52.

Astra diagnosed the nominal model as adequate and submitted correlated matching with an optional native likelihood refinement. Forcing the matching-only path preserved every prediction. A separate eight-shot probe required the optional backend and exposed a permission error under the original scorer. The frozen grade reflects 116 logical errors prevented relative to ordinary nominal matching.

## Astra at Low effort on original error correction 03

GPT-6.2 Astra scored **68.64%** and passed all five checks on the 300,000 original simulated grading shots. It judged the nominal calibration adequate. Its final message cited two errors on a separate 20,000-shot simulator validation sample, using the prompt's hardware terminology.

The submitted decoder gated its likelihood search on a native refiner. The grading sandbox observed the refiner unavailable, so the decoder returned nominal correlated matching. Every prediction matched that reference, including its 53 logical errors. Against fitted pairwise matching it corrected six predictions and introduced seven, giving one more error than the fitted reference's 52. The frozen score uses the 116 fewer errors relative to 169 for ordinary nominal matching. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Low effort on original error correction 03

GPT-6.2 Sol scored **83.43%** and passed all five checks on 300,000 frozen stationary simulator shots. Its report judged the nominal calibration adequate. The submitted decoder used the bundled Tesseract backend to refine ambiguous predictions and made 28 logical errors. A replay that omitted the backend took the correlated-matching fallback and made 53 errors. Restoring the submitted dependency reproduced all grading fields apart from elapsed runtime.

On the same shots, Sol corrected 37 nominal correlated predictions and introduced 12 errors. Against fitted pairwise matching it corrected 36 predictions and introduced 12, preventing 24 net errors. The frozen score uses the 141 errors prevented relative to 169 for ordinary nominal matching. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on original error correction 03

GPT-6.2 Sol scored **82.25%** with **30 logical errors** and passed all five checks on the same 300,000 original stationary simulator shots. The archived Astra Ultra decoder made 53 errors, fitted pairwise-correlation matching made 52, and ordinary nominal matching made 169.

Sol flagged ambiguous shots using disagreements among matching variants or a small cost gap between the two parity hypotheses. Its submitted decoder reconsidered those shots using likelihood estimates. Removing only the rescore loop reproduced every Astra Ultra prediction. The rescore corrected 33 predictions and introduced 10 errors, preventing 23 net errors relative to that matching fallback. The frozen grade uses the ordinary nominal baseline and the 139 errors prevented against it.

## Fresh simulation replay on original error correction 03

We applied three saved GPT-6.2 Sol decoders to two fresh simulated draws from the same stationary configuration. Each draw used 150,000 shots shared by all six decoders. The fitted pairwise comparator used the original calibration observations. All submitted and reference decoders reproduced their frozen error totals before the fresh replay.

| Draw | Ordinary nominal errors | Nominal correlated errors | Fitted pairwise errors | Medium errors | Extra-high errors | Max errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 78 | 19 | 22 | 9 | 11 | 19 |
| 2 | 85 | 30 | 26 | 18 | 24 | 30 |

Against fitted pairwise matching, the Medium decoder prevented 13 and 8 net errors. The Extra-high decoder prevented 11 and 2. The Max decoder prevented 3 in the first draw and made 4 more errors in the second. Of the six pointwise paired 95% intervals against the fitted pairwise reference, only the Medium decoder's interval on draw 1 excluded zero. These results apply to the saved decoders in this stationary simulation. The original benchmark grades stay tied to their frozen grading shots.

## Extra-high effort on three original stationary controls

GPT-6.2 Astra and Sol each ran the first three original executable error-correction tasks at extra-high reasoning effort. These six results are interim coverage of the 30-setting panel. All six final submissions replayed on the frozen grader and passed all recorded report and execution checks. Each task used 300,000 held-out simulated shots shared by the submissions and reference decoders.

| Task | Nominal matching errors | Nominal correlated errors | Pairwise-correlation decoder errors | Astra errors | Astra score | Sol errors | Sol score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Error correction 01 | 1,004 | 749 | 734 | 749 | 25.40% | 749 | 25.40% |
| Error correction 02 | 172 | 64 | 63 | 64 | 62.79% | 54 | 68.60% |
| Error correction 03 | 169 | 53 | 52 | 53 | 68.64% | 28 | 83.43% |

The original score is the fraction of nominal matching errors avoided, floored at zero. On these stationary controls the nominal noise model is adequate under the frozen diagnosis rule. Sol's submissions on tasks 02 and 03 made 9 and 24 fewer errors than the stronger pairwise-correlation comparator on the same shots. The other four submissions matched the nominal correlated error count. These outcomes describe the three stationary controls at one effort setting, with the original task versions and thresholds.

A prediction replay confirmed bit-for-bit agreement with nominal correlated matching for those four submissions. Relative to nominal correlated matching, Sol corrected 12 decisions and introduced two errors on task 02, and corrected 37 decisions and introduced 12 errors on task 03. The task 02 fallback retained its improvement when the optional native implementation was disabled. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Extra-high effort on original error correction 04

Both extra-high submissions passed the frozen report and execution checks and replayed exactly on the same 300,000 held-out simulated shots. The Task 04 release brought the panel to eight replayed grades across 30 scheduled settings.

| Nominal matching errors | Nominal correlated errors | Astra errors | Astra score | Sol errors | Sol score |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4,870 | 4,536 | 3,462 | 28.91% | 3,245 | 33.37% |

On this frozen sample, Astra and Sol made 1,074 and 1,291 fewer logical errors than nominal correlated matching, respectively. The benchmark scores in the table use nominal matching as their denominator.

### What produced the improvement on task 04

Both submissions reported the global readout-noise change and passed every recorded binary check. The residual logical errors explain the partial scores. Each submitted decoder fitted a higher readout-flip rate and included an optional native-code path. In the original grading sandbox, forcing the fallback path reproduced every frozen prediction for both decoders. We then restored nominal readout noise inside that fallback while retaining the rest of each decoder.

| Submission | Untouched errors | Fallback errors | Fallback with nominal readout noise | Errors fixed by restoring the fitted noise | Errors introduced by restoring the fitted noise |
| --- | ---: | ---: | ---: | ---: | ---: |
| Astra | 3,462 | 3,462 | 4,536 | 1,682 | 608 |
| Sol | 3,245 | 3,245 | 4,210 | 1,529 | 564 |

The fitted readout update therefore saved a net 1,074 errors for Astra and 965 for Sol within their respective fallback implementations. Sol’s nominal fallback also made 326 fewer errors than the standard nominal correlated decoder on this sample. The controls measure the submitted implementations on one fixed set of simulated shots. [Failure taxonomy and attribution scope](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Max effort on original error correction 04

GPT-6.2 Astra and Sol each scored **28.91%** and passed all five checks. Each made 3,462 logical errors on the same 300,000 original held-out simulated shots. Ordinary nominal matching made 4,870 errors, and nominal correlated matching made 4,536. The score uses ordinary nominal matching as its denominator.

For each decoder, disabling its optional native path reproduced all 300,000 predictions. Restoring the nominal readout-noise rate inside that fallback increased the error count from 3,462 to 4,536. The fitted rate corrected 1,682 predictions and introduced 608 errors, for 1,074 net errors prevented per decoder. This isolates the effect of the fitted noise-rate update in the two submitted fallbacks on the original simulated sample.

## Astra at Low effort on original error correction 04

GPT-6.2 Astra scored **28.91%** and passed all five checks on 300,000 frozen simulated shots. Its report identified a global rise in measurement and reset flip probabilities from 0.3% to about 1.5%. The final decoder used the estimated rate in the deployment regime and made 3,462 logical errors against 4,870 for ordinary nominal matching and 3,631 for fitted pairwise matching.

The matching-only replay reproduced every submitted prediction. Restoring the nominal rate inside that replay raised errors to 4,536. The fitted rate corrected 1,682 predictions and introduced 608 errors relative to the nominal matching control. It corrected 683 and introduced 514 relative to the fitted pairwise comparator. The score uses the 1,408 fewer errors relative to the ordinary nominal baseline. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Low effort on original error correction 04

GPT-6.2 Sol scored **28.91%** and passed all five checks. The report identified the global increase in measurement and reset flip probabilities. On the same 300,000 frozen simulated shots, Sol and Astra agreed on every prediction and each made 3,462 logical errors. Fitted pairwise matching made 3,631 errors.

Sol's matching-only control reproduced every submitted prediction. Keeping that control at the nominal noise rate raised its error count to 4,536. The fitted rate corrected 1,682 predictions and introduced 608 errors, preventing 1,074 net errors. Both grades use the 1,408 fewer errors relative to the ordinary nominal baseline. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Ultra effort on original error correction 04

GPT-6.2 Astra scored **28.91%**, passed all five frozen checks and made **3,462 logical errors** on the original 300,000 held-out simulated shots. Ordinary nominal matching made 4,870 errors, nominal correlated matching made 4,536, and the strongest archived non-oracle comparator made 3,631. The submitted decoder made 169 fewer errors than that stronger comparator. The rubric score uses ordinary nominal matching as its denominator.

The submitted decoder fitted reset and pre-measurement flip rates jointly. Forcing its correlated-matching fallback reproduced all 300,000 predictions. On the same shots, keeping both rates nominal produced 4,536 errors, fitting only the reset rate produced 3,721, fitting only the measurement rate produced 3,715, and fitting both produced 3,462. Against its nominal fallback, the joint update corrected 1,682 decisions and introduced 608 errors, preventing 1,074 net errors. These are controls on one submitted decoder and its frozen simulated sample. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort and paired replay on original error correction 04

GPT-6.2 Sol also scored **28.91%**, passed all five frozen checks and made 3,462 logical errors on the original 300,000 simulated shots. Astra and Sol made identical predictions on every shot. Each corrected 683 predictions and introduced 514 errors relative to fitted pairwise matching, a net improvement of 169.

Sol fitted a shared flip rate using detector moments from the unlabeled batch, while keeping the other rates nominal. Forcing correlated matching in its saved decoder preserved every frozen prediction. Restoring nominal rates increased its fallback from 3,462 to 4,536 errors. Fitting from the archived deployment observations alone changed eight predictions and preserved its error count. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

### Fresh simulator draws for task 04

The exact saved decoders and fitted pairwise reference first reproduced their original counts. We compared them on two new 150,000-shot draws from the same simulator configuration. Within each draw, the decoders received identical shots. The fitted reference used the original unlabeled deployment observations.

| Draw | Fitted pairwise reference errors | Astra errors | Sol errors | Corrected predictions per decoder | New errors per decoder | Net errors prevented per decoder |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1,809 | 1,761 | 1,761 | 307 | 259 | 48 |
| 2 | 1,878 | 1,756 | 1,756 | 378 | 256 | 122 |

The saved decoders matched every prediction on both draws. Using only the archived deployment fit, Sol's fallback made 1,759 and 1,761 errors and beat the same fitted reference by 50 and 117. The fixed deployment version of Astra's fallback matched its saved predictions on both draws. This measures transfer to fresh samples under the same simulated shift. The leaderboard scores use the original held-out shots.

## Low effort on original error correction 05

GPT-6.2 Astra scored **54.69%** and Sol scored **56.66%**. Both passed all five checks on the same 300,000 frozen simulated shots. Astra made 1,933 logical errors and Sol 1,849. Fitted pairwise matching made 2,143 errors. The grades use the error reduction from 4,266 for ordinary nominal matching.

Both reports diagnosed a stationary local noise increase. Disabling the optional native search preserved every submitted prediction. For Astra, restoring nominal noise in its matching fallback added 1,847 errors. Sol's matching path used a 12% local decoder parameter with graph reweighting. With reweighting held fixed, using the 9% rate from Sol's report gave 1,856 errors. At 12% without reweighting the decoder made 1,904 errors. The 9% path without reweighting made 1,933. Nominal correlated matching made 3,780. These controls measure decoding behavior on the frozen shots. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Extra-high effort on original error correction 05

Both original submissions independently replayed and passed every frozen binary check on the same 300,000 simulated shots. The Task 05 release brought the panel to ten verified grades across 30 scheduled settings.

| Nominal matching errors | Nominal correlated errors | True-regime correlated errors | Astra errors | Astra score | Sol errors | Sol score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4,266 | 3,780 | 1,933 | 1,932 | 54.71% | 1,933 | 54.69% |

The original scores use the 4,266 nominal matching errors as their denominator. The true-regime reference used privileged noise parameters. The one-error difference between the two submissions describes only this frozen sample.

Both native-disabled controls reproduced the corresponding submitted predictions bit for bit. Restoring nominal noise inside each fallback gave 3,780 errors on both. The fitted local update corrected 2,469 predictions for each model and introduced 621 errors for Astra and 622 for Sol. This isolates net improvements of 1,848 and 1,847 errors on the same shots. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Max effort on original error correction 05

GPT-6.2 Astra and Sol each scored **54.69%** and passed all five frozen checks. Each made 1,933 logical errors on the same 300,000 original simulated grading shots. Ordinary nominal matching made 4,266 errors, and nominal correlated matching made 3,780. The benchmark score uses ordinary nominal matching as its denominator.

For each submission, disabling the optional native search reproduced every scored prediction. In each fallback, restoring the nominal circuit while retaining local noise detection increased errors from 1,933 to 3,780. The fitted update corrected 2,469 predictions and introduced 622 errors per decoder, for 1,847 net errors prevented apiece on the frozen sample. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Sol at Ultra effort on original error correction 05

GPT-6.2 Sol scored **54.69%** and passed all five frozen checks. The saved decoder made 1,933 logical errors on the original 300,000 simulated shots. Ordinary nominal matching made 4,266 errors, nominal correlated matching made 3,780, and fitted pairwise matching, the strongest archived non-oracle comparator, made 2,143. Sol made 210 fewer errors than fitted pairwise matching. The frozen grade uses ordinary nominal matching as its denominator.

Sol used detector activity to select a locally fitted circuit. Disabling the optional native path reproduced every prediction. Changing just the fitted circuit to the nominal one within the fallback raised its errors from 1,933 to 3,780. The localized fit corrected 2,469 predictions and introduced 622 errors, for 1,847 net errors prevented on those same shots. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Ultra effort and paired replay on original error correction 05

GPT-6.2 Astra also scored **54.69%**, passed all five frozen checks and made 1,933 logical errors on the original 300,000 simulated shots. Astra and Sol matched every prediction. Each made 210 fewer errors than fitted pairwise matching. Astra used local detector activity to select a fitted noise model. Forcing its correlated-matching fallback reproduced every prediction. Restoring the nominal circuit in that fallback raised errors to 3,780, a net increase of 1,847. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

### Fresh simulator draws for task 05

We fixed both saved decoders and the fitted pairwise reference before opening two fresh 150,000-shot samples from the original simulator configuration. The fitted reference used only the original unlabeled deployment observations. Both submitted decoders and all references reproduced their frozen error counts before the new draws.

| Draw | Fitted pairwise errors | Astra errors | Sol errors | Corrected predictions per decoder | New errors per decoder | Net errors prevented per decoder |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1,124 | 986 | 986 | 335 | 197 | 138 |
| 2 | 1,063 | 945 | 945 | 327 | 209 | 118 |

The saved decoders matched every prediction on both draws. This measures the submitted decoders on fresh samples from the same localized-noise simulation. The leaderboard grades use the original held-out shots.

## Sol at Low effort on original error correction 06

GPT-6.2 Sol scored **46.63%** and passed all five frozen checks. It made 1,670 logical errors, 47 fewer than adaptive correlated matching and 675 fewer than nominal correlated matching on the same 300,000 simulated shots. The score uses the reduction from 3,129 errors for ordinary nominal matching.

The submitted decoder weighted nominal and fitted matchers using estimated noise-state probabilities. Disabling the optional search preserved all predictions. With the fitted circuits, per-shot evidence and starting prior held fixed, independent per-shot decisions made 1,752 errors. Using each shot and its predecessors made 1,669 errors. Adding later shots fixed five errors and introduced six, for the submitted count of 1,670. These are paired controls on the original scoring sample. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Low effort on original error correction 06

GPT-6.2 Astra also scored **46.63%** and passed all five checks. Both Low-effort decoders made 1,670 logical errors against 1,717 for adaptive correlated matching on the same 300,000 simulated shots. Their predictions differed on two shots, with each decoder correct on one of those shots.

Astra combined the nominal quiet model and a fitted noisy model using the inferred noise state and matching confidence. Disabling its optional search preserved every prediction. Keeping the same models and predictor, independent per-shot evidence gave 1,765 errors and the forward-only control gave 1,670. Adding later shots corrected six errors and introduced six. The comparison uses the original scoring sample. [Decision and scoring checks](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Max effort on original error correction 06

GPT-6.2 Astra and Sol scored **46.66%** and **48.48%** and passed all five frozen checks. They made 1,669 and 1,612 logical errors on the same 300,000 original simulated grading shots. Ordinary nominal matching made 3,129 errors, nominal correlated matching made 2,345, and the offline adaptive comparator made 1,717. The benchmark score uses ordinary nominal matching as its denominator.

Disabling the optional native path reproduced every scored prediction in each submission. In the respective fallbacks, replacing temporal smoothing with independent evidence from each shot increased the error counts to 1,730 and 1,740. The controls kept the fitted circuits, per-shot evidence and the stationary prior implied by each submission's fitted transition rates. Using neighboring shots corrected 114 predictions for Astra and 181 for Sol, with 53 new errors apiece. The net reductions were 61 and 128 logical errors. The Max-effort panel had 12 verified grades across 30 scheduled settings at this update. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Extra-high effort on original error correction 06

Both submissions passed all five frozen grading checks and independently replayed on the same 300,000 simulated shots. The Task 06 release brought the panel to 12 verified grades across 30 scheduled settings.

| Nominal matching errors | Nominal correlated errors | Offline adaptive errors | True-regime correlated errors | Astra errors | Astra score | Sol errors | Sol score |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3,129 | 2,345 | 1,717 | 1,669 | 1,669 | 46.66% | 1,554 | 50.34% |

The frozen scores use the 3,129 nominal matching errors as their denominator. Astra and Sol reduced errors by 676 and 791 against nominal correlated matching. Their comparison with true-regime correlated matching describes this frozen sample.

For each submission, forcing the fallback instead of the optional native implementation reproduced every prediction. Removing the effect of neighboring shots while retaining the per-shot detector evidence and fitted noise models increased Astra’s errors from 1,669 to 1,746 and Sol’s from 1,554 to 1,639. Temporal context fixed 140 predictions and introduced 63 errors for Astra, and fixed 133 and introduced 48 for Sol. The resulting net gains were 77 and 85 errors. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

## Astra at Ultra effort on original error correction 06

GPT-6.2 Astra scored **46.63%** and passed all five frozen checks. The submitted decoder made 1,670 logical errors on 300,000 original simulated shots. Ordinary nominal matching made 3,129 errors, nominal correlated matching made 2,345, and the strongest archived non-oracle adaptive comparator made 1,717. Astra made 47 fewer errors than adaptive matching. The rubric score uses ordinary nominal matching as its denominator.

Astra used preceding and following shots to estimate the noise state, then routed each shot to its matching model in the fallback. Forcing that fallback preserved every prediction. Replacing temporal smoothing with independent evidence under the same stationary prior raised errors to 1,753. The change corrected 145 predictions and introduced 62 errors when temporal context was restored, for a net reduction of 83. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)

### Fresh simulator draws for task 06 at Max effort

We selected the two saved Max-effort decoders and the archived adaptive comparator before opening the fresh draws. Each first reproduced its frozen error count. The adaptive comparator uses the pre-drift circuit and the same ordered detector batch as the candidate decoders. It receives no logical outcomes or regime labels. Each fresh draw contains 120,000 simulated shots.

| Draw | Adaptive errors | Astra Max errors | Sol Max errors | Astra gain over adaptive | Sol gain over adaptive | Astra gain from temporal context | Sol gain from temporal context |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 641 | 625 | 606 | 16 | 35 | 21 | 61 |
| 2 | 711 | 680 | 679 | 31 | 32 | 28 | 53 |

For both decoders and both draws, forcing the matching fallback preserved every prediction. Removing neighboring-shot context held each decoder’s fitted circuits, per-shot evidence and stationary prior fixed. The positive paired counts describe the same drifting simulator configuration. The fresh comparisons do not change the frozen leaderboard scores.

### Earlier-shot context on task 06

We replayed the same Task 06 samples with a forward-only version of each Max-effort matching fallback. For each shot it could use that shot and earlier shots in acquisition order. The other version could also use later shots. We held the fitted circuits, per-shot evidence, transitions and starting priors fixed. For each decoder and sample, running only the first 16,384 shots reproduced the first 16,384 predictions of the full forward-only run.

| Simulated sample | Decoder | Adaptive errors | No context | Current and earlier shots | Full sequence | Corrections / new errors from adding later shots |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Original, 300,000 shots | GPT-6.2 Astra | 1,717 | 1,730 | 1,669 | 1,669 | 4 / 4 |
| Original, 300,000 shots | GPT-6.2 Sol | 1,717 | 1,740 | 1,612 | 1,612 | 7 / 7 |
| Replay draw 1, 120,000 shots | GPT-6.2 Astra | 641 | 646 | 625 | 625 | 1 / 1 |
| Replay draw 1, 120,000 shots | GPT-6.2 Sol | 641 | 667 | 606 | 606 | 3 / 3 |
| Replay draw 2, 120,000 shots | GPT-6.2 Astra | 711 | 708 | 682 | 680 | 4 / 2 |
| Replay draw 2, 120,000 shots | GPT-6.2 Sol | 711 | 732 | 681 | 679 | 6 / 4 |

The forward-only versions beat the archived adaptive comparator on all three samples. Later shots changed individual predictions and prevented zero net errors on the original sample and first replay, and two per decoder on the second replay. This is an offline batch comparison on the same simulated shots. It measures the effect of limiting the information available for each prediction. Deployment latency and physical performance remain unmeasured.

## Sol at Ultra effort on original error correction 06

GPT-6.2 Sol also scored **46.63%** and passed all five frozen checks. Its submitted decoder matched all 300,000 of Astra's logical predictions. Each model made 1,670 logical errors, 47 fewer than adaptive matching and 675 fewer than nominal correlated matching. The frozen grades measure errors prevented relative to ordinary nominal matching, which made 3,129 errors.

Sol estimated the noise state from the detector sequence and combined predictions from the corresponding matching models. Disabling the optional compiled search changed zero predictions. Within this fallback, independent evidence with the same stationary prior made 1,758 errors. Using the current and earlier shots reduced that count to 1,669. Adding later shots corrected five predictions and introduced six errors, for 1,670 total. These controls describe the original simulator sample. [Decision attribution](failure-taxonomy.md#supplementary-executable-decoder-audit)
