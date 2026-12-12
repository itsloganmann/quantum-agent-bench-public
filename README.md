# Quantum Agent Bench

Quantum Agent Bench tests how AI agents diagnose and repair faults in simulated quantum devices and interpret measurements from a physical quantum processor. The grader uses separate measurements to test each submission. Logan Mann and Pranav Reddy built the benchmark at UC Santa Barbara.

- [Interactive benchmark and leaderboard](https://quantum-agent-bench.pages.dev/)
- [December 8 manuscript correction and paired pilot results](paper/2026-12-08-correction/) · [Archived November 30 preprint](https://doi.org/10.5281/zenodo.24766459)
- [Public benchmark task specification](docs/kaggle-benchmarks-port.md) and [readout task sample](envs/readout_drift/TASK.md)
- [Public software v0.3.0](https://doi.org/10.5281/zenodo.24754604), [readout data](https://doi.org/10.5281/zenodo.24873733), and [instructions for the eight-case replay](docs/readout-release.md)
- [Public replay kit](https://qab-replay-43dae2.pages.dev/review/43dae23fb4b5/quantum-agent-bench-readout-replay.zip) and [source pinned by the paper](https://github.com/pkarakala/qec-drift-bench/tree/7c3804ca5e02063c8e378926e0d2830d945e7161/mismatch)
- [Stim-to-Cirq annotation replay](docs/stimcirq-replay.md#independent-replay) · two toy circuits and the independent reproduction credit.
- [AI Commons disclosed readout replay](docs/ai-commons-readout.md) · Claude Opus 5.5 scored 53.75% on eight public synthetic cases.
- [European call pricing pilot](docs/quant-finance-pilot.md) · nine Codex models evaluated in simulation and a separate IQM Garnet run with 4,096 terminal measurements.
- [Physical readout on IQM Garnet](docs/garnet-replay.md) · all eight models with a graded High-effort submission matched the calibration lookup at 65.75% on the original acquisition. Two archived rules scored 67.02% on a fresh acquisition.
- [Small-model post-training check](docs/post-training-smoke.md) · a Qwen3-0.6B adapter showed no gain on two synthetic readout slices or a separate quantum coding check.
- [UCSB College IT evaluations](docs/ucsb-college-it-evaluation.md) · verified results for all five generation models and both retrieval endpoints. Each task version has its own score table.
- [Cloudflare Workers AI evaluation](docs/cloudflare-workers-ai-evaluation.md) · GPT-OSS 120B averaged 31.31% across eight disclosed compact readout cases.
- [Error-correction baseline and difficulty](docs/qec-baseline-calibration.md) · on 12 fresh cases, Astra scored 99.72% and Sol scored 89.73% at high effort. The version missed the below-80% difficulty target.
- [Executable error-correction audit at medium effort](docs/qec-baseline-calibration.md#medium-effort-executable-decoder-audit) · 24 of 27 replayed original grades reduced errors relative to nominal, two tied, and one had more errors. A separate revision clarifies the scorer’s runtime.
- [Archived medium-effort QEC task scores](docs/qec-baseline-calibration.md#archived-medium-effort-qec-task-scores) · 29 verified grades across the original and accepted runtime versions. On the 14 tasks with grades for both models, GPT-6.2 Astra averaged 50.94% and Sol averaged 53.87%.
- [Archived high-effort error-correction audit](docs/qec-baseline-calibration.md#archived-high-effort-executable-decoder-audit) · 138 original grades compared with exact frozen baselines. Against the nominal correlated decoder, 67 had fewer logical errors, 20 tied, and 51 had more.
- [Reduced-observation QEC calibration](docs/qec-baseline-calibration.md#reduced-observation-qec-calibration-v1) · Eight high-effort models scored between 22.54% and 77.14% on the same reduced-observation QEC simulation. GPT-5.6 Luna earned the highest score on this case and was the only model to clear the repair gate.
- [Reduced-observation QEC at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-the-reduced-observation-case) · Seven replayed grades from eight attempts. Astra cleared the repair gate on both draws and scored 97.87%.
- [Reduced-observation QEC at max effort](docs/qec-baseline-calibration.md#max-effort-on-the-reduced-observation-case) · Two replayed grades from eight attempts. GPT-6 Luna scored 92.00%, and GPT-6 Sol scored 47.86%.
- [Codex operating-window comparison](integrations/harbor/followup/operating_windows/README.md#matched-codex-models) · nine models have complete High-effort scores on the same 18 simulated control-pulse and readout tasks. [GPT-6.3 Astra comparison with the unchanged setting](integrations/harbor/followup/operating_windows/README.md#comparison-with-keeping-the-previous-setting).
- [Codex reasoning-effort comparison](integrations/harbor/followup/operating_windows/README.md#matched-reasoning-efforts) · GPT-6.2 Astra and Sol each scored within about 0.1 percentage point across six reasoning settings on 18 matched tasks. At extra-high effort on those tasks, GPT-6.1 Terra scored 72.68% and GPT-6.1 Sol scored 72.77%.
- [GPT-6 Astra and Sol at medium effort](integrations/harbor/followup/operating_windows/README.md#gpt-6-astra-and-sol-at-medium-effort) · 36 replayed grades on the same 18 operating-window tasks. GPT-6 Astra averaged 72.74% and GPT-6 Sol averaged 72.63%.
- [GPT-6 Astra and Sol at max effort](integrations/harbor/followup/operating_windows/README.md#gpt-6-astra-and-sol-at-max-effort) · 36 replayed grades on the same 18 operating-window tasks. GPT-6 Astra averaged 72.76% and GPT-6 Sol averaged 68.92%.
- [GPT-6 Astra and Sol at low effort](integrations/harbor/followup/operating_windows/README.md#gpt-6-astra-and-sol-at-low-effort) · 36 replayed grades on the same 18 operating-window tasks. GPT-6 Astra averaged 72.72% and GPT-6 Sol averaged 72.35%.
- [GPT-6 Astra and Sol at extra-high effort](integrations/harbor/followup/operating_windows/README.md#gpt-6-astra-and-sol-at-extra-high-effort) · 36 replayed grades on the same 18 operating-window tasks. GPT-6 Astra averaged 72.78% and GPT-6 Sol averaged 72.64%.
- [GPT-6 Astra and Sol at ultra effort](integrations/harbor/followup/operating_windows/README.md#gpt-6-astra-and-sol-at-ultra-effort) · 36 replayed grades on the same 18 operating-window tasks. GPT-6 Astra averaged 72.74% and GPT-6 Sol averaged 72.76%.
- [GPT-6.1 Terra and Sol at max effort](integrations/harbor/followup/operating_windows/README.md#gpt-61-terra-and-sol-at-max-effort) · 36 replayed grades on the same 18 operating-window tasks. Terra averaged 72.76% and Sol averaged 72.78%.
- [GPT-6.1 Terra and Sol at ultra effort](integrations/harbor/followup/operating_windows/README.md#gpt-61-terra-and-sol-at-ultra-effort) · 36 replayed grades on the same 18 operating-window tasks. Both models scored 72.76% at two-decimal precision.
- [GPT-6 Luna and GPT-5.6 Luna at max effort](integrations/harbor/followup/operating_windows/README.md#gpt-6-luna-and-gpt-56-luna-at-max-effort) · 36 replayed grades on the same 18 simulated operating-window tasks. GPT-6 Luna averaged 72.68% and GPT-5.6 Luna averaged 72.61%.
- [GPT-6 Luna and GPT-5.6 Luna at medium effort](integrations/harbor/followup/operating_windows/README.md#gpt-6-luna-and-gpt-56-luna-at-medium-effort) · 36 verified grades on the same 18 tasks. GPT-6 Luna averaged 70.23% and GPT-5.6 Luna averaged 72.12%.
- [GPT-6 Luna and GPT-5.6 Luna at extra-high effort](integrations/harbor/followup/operating_windows/README.md#gpt-6-luna-and-gpt-56-luna-at-extra-high-effort) · 36 verified grades on the same 18 tasks. GPT-6 Luna averaged 72.77% and GPT-5.6 Luna averaged 72.43%.
- [GPT-6 Luna and GPT-5.6 Luna at low effort](integrations/harbor/followup/operating_windows/README.md#gpt-6-luna-and-gpt-56-luna-at-low-effort) · 36 verified grades on the same 18 tasks. GPT-6 Luna averaged 71.02% and GPT-5.6 Luna averaged 71.76%.
- [Mixed-device pulse reasoning effort](integrations/harbor/followup/operating_windows/README.md#separate-mixed-device-pulse-comparison) · 24 matched grades across six reasoning settings on two other pulse tasks. At ultra effort, Astra and Sol scored 84.34% and 84.29% on Control pulses 03, and 75.32% and 70.23% on Control pulses 06.
- [Showcase and Garnet reasoning effort](integrations/harbor/followup/band/README.md#gpt-61-terra-and-sol-at-max-effort) · GPT-6.2 Astra and Sol had identical grades across all six reasoning settings on the five showcase tasks and the original IQM Garnet readout task. GPT-6.1 Terra and Sol matched the five showcase grades at medium, extra-high, max and ultra effort. The two max-effort Garnet attempts were unscored.
- [Earlier pulse and readout reasoning effort](docs/codex-51-task-high-effort.md#matched-medium-effort-on-ten-earlier-tasks) · 100 matched grades across low, medium, extra-high, max and ultra on ten earlier versions. At ultra effort, Astra and Sol averaged 50.21% and 52.52%.
- [GPT-6.1 Terra and Sol on ten earlier tasks](docs/codex-51-task-high-effort.md#gpt-61-terra-and-sol-at-medium-effort-on-ten-earlier-tasks) · 20 medium-effort grades replayed on earlier task versions. Terra averaged 32.07% and Sol averaged 45.68%.
- [GPT-6.1 ultra on earlier tasks](docs/codex-51-task-high-effort.md#gpt-61-terra-and-sol-at-ultra-effort-on-ten-earlier-tasks) · 16 verified grades from 20 attempts. On the six tasks with grades for both models, Terra averaged 30.34% and Sol averaged 53.11%.
- [GPT-6.1 extra-high on earlier tasks](docs/codex-51-task-high-effort.md#gpt-61-terra-and-sol-at-extra-high-effort-on-ten-earlier-tasks) · 17 verified grades from 20 attempts. On the seven tasks with grades for both models, Terra averaged 35.59% and Sol averaged 54.96%.
- [GPT-6.1 max on earlier tasks](docs/codex-51-task-high-effort.md#gpt-61-terra-and-sol-at-max-effort-on-ten-earlier-tasks) · 15 verified grades from 20 attempts. On the 6 tasks with grades for both models, Terra averaged 54.59% and Sol averaged 50.41%.
- [GPT-6.1 Sol on earlier control-pulse tasks](docs/codex-51-task-high-effort.md#gpt-61-sol-recovery-on-earlier-control-pulse-tasks) · Five verified grades from seven separate recovery attempts.
- [51-task Codex scorecard](docs/codex-51-task-high-effort.md) · 408 reviewed rollouts across eight models at high reasoning effort. The scorecard shows 403 grades and five unscored attempts.

- [Matched QEC baseline audit](docs/qec-baseline-calibration.md#matched-baseline-audit-across-reasoning-efforts) · Across 190 verified grades on frozen simulated shots, 70 submitted decoders had fewer logical errors than the strongest available archived non-oracle reference. All 15 original tasks had at least one such result.
- [Prediction-level audit of original High-effort QEC ties](docs/qec-baseline-calibration.md#archived-high-effort-executable-decoder-audit) · All 20 submissions tied with nominal correlated matching reproduced every grading prediction, including four submissions on simulated drift tasks.
- [Matched High-effort comparison](docs/qec-baseline-calibration.md#what-changes-with-a-stronger-baseline) · on the 12 changed conditions, six models beat ordinary matching in 72 of 72 submissions and the strongest archived non-oracle decoder in 35 of 72. [How often equal scores hid different predictions](docs/qec-baseline-calibration.md#when-equal-scores-hide-different-predictions).
- [Diagnosis and repair on simulated QEC tasks](docs/qec-baseline-calibration.md#when-a-correct-diagnosis-falls-short-of-repair) · Among 214 graded submissions on changed conditions at 82c387a, 197 diagnosed the fault correctly and 124 passed all five checks. Four beat the strongest archived non-oracle decoder despite a missing report or incorrect diagnosis. [Counts by task](data/audits/qec-diagnosis-and-repair-82c387a.csv).
- [Same predictions, different report checks](docs/qec-baseline-calibration.md#same-decoder-predictions-different-report-checks) · Two GPT-6.2 Astra decoders made the same 305 errors on Task 14. Both scored 64.20%. Only the submission with a diagnosis report passed the five checks.
- [Baseline comparison on the current QEC versions](docs/qec-baseline-calibration.md#baseline-comparison-on-the-current-qec-versions) · Of 280 verified QEC grades, 260 beat ordinary nominal matching, 187 beat nominal correlated matching, and 127 beat the strongest archived non-oracle decoder for their task. All 15 current QEC tasks had an observed improvement. All nine ties with the grading baseline matched its predictions shot for shot. [Per-task counts](docs/qec-baseline-calibration.md#headroom-by-current-qec-task) · [Simulator data provenance](docs/qec-baseline-calibration.md#simulator-data-provenance).
- [Stationary controls and changed conditions](docs/qec-baseline-calibration.md#how-often-a-repair-beats-stronger-baselines) · In the December 11 snapshot at `c5b0cf3`, 197 of 210 submissions on changed conditions beat ordinary matching. Of those, 104 beat the strongest archived non-oracle reference.
- [Astra at Ultra effort on original error correction 15](docs/qec-baseline-calibration.md#astra-at-ultra-effort-on-original-error-correction-15) · Astra scored 45.80%, correctly diagnosed the fault and missed both repair checks.
- [Sol at Ultra effort on original error correction 15](docs/qec-baseline-calibration.md#sol-at-ultra-effort-on-original-error-correction-15) · Sol scored 46.85%, correctly diagnosed the fault and missed both repair checks.
- [Fresh simulation replay on original error correction 15](docs/qec-baseline-calibration.md#fresh-simulation-replay-on-original-error-correction-15) · The saved Extra-high Astra decoder prevented 3 and 6 net logical errors against adaptive correlated matching on two new 120,000-shot simulator draws.
- [Original error correction 01 at max effort](docs/qec-baseline-calibration.md#max-effort-on-original-error-correction-01) · GPT-6.2 Astra and Sol each scored 25.40%, passed all five frozen checks, and matched nominal correlated matching's logical error count.
- [Original error correction 01 at Ultra effort](docs/qec-baseline-calibration.md#ultra-effort-on-original-error-correction-01) · Astra and Sol each scored 25.40% and produced identical predictions on 300,000 simulated shots. Both made 15 more logical errors than fitted pairwise-correlation matching.
- [Fresh stationary replay on original error correction 01](docs/qec-baseline-calibration.md#fresh-stationary-replay-on-original-error-correction-01) · Saved GPT-6.1 Sol and GPT-6 Astra decoders beat fitted pairwise-correlation matching on both new 150,000-shot simulator draws.
- [Original error correction 02 at max effort](docs/qec-baseline-calibration.md#max-effort-on-original-error-correction-02) · GPT-6.2 Astra and Sol each scored 77.91% and made 25 fewer logical errors than pairwise-correlation matching.
- [Original error correction 02 at Ultra effort](docs/qec-baseline-calibration.md#ultra-effort-on-original-error-correction-02) · Astra scored 62.79% and Sol 65.12%. Sol made three fewer logical errors than fitted pairwise-correlation matching. Astra matched nominal correlated matching.
- [Fresh stationary replay on original error correction 02](docs/qec-baseline-calibration.md#fresh-stationary-replay-on-original-error-correction-02) · Both saved Max-effort decoders beat all three comparison decoders on both independent simulated samples.
- [Original error correction 03 at max effort](docs/qec-baseline-calibration.md#max-effort-on-original-error-correction-03) · GPT-6.2 Astra and Sol each scored 68.64% and reproduced every prediction from nominal correlated matching.
- [Original error correction 03 at Ultra effort](docs/qec-baseline-calibration.md#sol-at-ultra-effort-on-original-error-correction-03) · Astra scored 68.64% and Sol scored 82.25%. Both passed all five checks. Sol's final rescoring step prevented 23 net errors against the matching fallback.
- [Fresh replay of original error correction 03](docs/qec-baseline-calibration.md#fresh-simulation-replay-on-original-error-correction-03) · Sol's saved Medium and Extra-high decoders made fewer logical errors than the fitted pairwise comparator on both 150,000-shot draws. The original scores are unchanged.
- [Original error correction at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-three-original-stationary-controls) · six independently replayed grades from the first three stationary controls. GPT-6.2 Sol made 9 and 24 fewer errors than the pairwise-correlation comparator on tasks 02 and 03 on the same held-out shots.
- [Original error correction 04 at max effort](docs/qec-baseline-calibration.md#max-effort-on-original-error-correction-04) · Astra and Sol each scored 28.91%. In matched controls, the fitted readout-noise update prevented 1,074 net errors in each decoder’s fallback.
- [Original error correction 04 at Ultra effort](docs/qec-baseline-calibration.md#astra-at-ultra-effort-on-original-error-correction-04) · Astra scored 28.91% and made 169 fewer logical errors than the strongest archived non-oracle comparator.
- [Original error correction 04 paired Ultra replay](docs/qec-baseline-calibration.md#sol-at-ultra-effort-and-paired-replay-on-original-error-correction-04) · Sol also scored 28.91%. The two saved decoders matched every prediction and beat fitted pairwise matching on two fresh simulator draws.
- [Original error correction 04 at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-04) · Astra and Sol scored 28.91% and 33.37%, with paired controls tracing the gains to the fitted readout correction.
- [Original error correction 05 at max effort](docs/qec-baseline-calibration.md#max-effort-on-original-error-correction-05) · GPT-6.2 Astra and Sol each scored 54.69%. The fitted local noise model prevented 1,847 net errors in each matched fallback.
- [Sol at Ultra effort on original error correction 05](docs/qec-baseline-calibration.md#sol-at-ultra-effort-on-original-error-correction-05) · Sol scored 54.69% and made 210 fewer errors than fitted pairwise matching.
- [Original error correction 05 paired Ultra replay](docs/qec-baseline-calibration.md#astra-at-ultra-effort-and-paired-replay-on-original-error-correction-05) · Astra also scored 54.69%. Both saved decoders matched every prediction and beat fitted pairwise matching on two fresh simulator draws.
- [Original error correction 05 at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-05) · Astra and Sol scored 54.71% and 54.69%.
- [Original error correction 06 at max effort](docs/qec-baseline-calibration.md#max-effort-on-original-error-correction-06) · GPT-6.2 Astra and Sol scored 46.66% and 48.48%. Using neighboring shots prevented 61 and 128 net errors in the respective matched fallbacks.
- [Original error correction 06 Ultra and fresh replay](docs/qec-baseline-calibration.md#astra-at-ultra-effort-on-original-error-correction-06) · Astra Ultra scored 46.63%. In a separate replay, both saved Max-effort decoders beat adaptive matching on two fresh simulator draws.
- [Sol Ultra on original error correction 06](docs/qec-baseline-calibration.md#sol-at-ultra-effort-on-original-error-correction-06) · Sol scored 46.63% and matched all 300,000 of Astra's logical predictions. Both beat adaptive matching by 47 errors.
- [Earlier-shot context on error correction 06](docs/qec-baseline-calibration.md#earlier-shot-context-on-task-06) · The forward-only Max-effort variants beat adaptive matching on all three simulated samples. Adding later shots prevented zero, zero and two net errors per decoder.
- [Original error correction 06 at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-06) · Astra and Sol scored 46.66% and 50.34%.
- [Original error correction 07 at max effort](docs/qec-baseline-calibration.md#max-effort-on-original-error-correction-07) · GPT-6.2 Sol scored 45.74% and made 611 fewer logical errors than adaptive matching.
- [Original error correction 09 at max effort](docs/qec-baseline-calibration.md#max-effort-on-original-error-correction-09) · Astra scored 41.01% from its decoder and missed all five checks after reaching the tool limit before saving the report. Sol scored 34.49%, diagnosed the drift and missed both repair checks.
- [Original error correction 10 at max effort](docs/qec-baseline-calibration.md#max-effort-on-original-error-correction-10) · Astra scored 47.72% and Sol scored 18.02%. Their matched temporal controls prevented 917 and 186 net errors.
- [Original error correction 11 at max effort](docs/qec-baseline-calibration.md#max-effort-on-original-error-correction-11) · Astra and Sol each scored 58.12% and passed all five checks. They made identical predictions across 300,000 shots and had three more errors than adaptive matching.
- [Original error correction 12 at max effort](docs/qec-baseline-calibration.md#sol-at-max-effort-on-original-error-correction-12) · Astra scored 45.70% and Sol 45.80%. Both diagnosed the moving fault and missed both repair checks. The two decoders disagreed on three of 300,000 predictions.
- [Sol Ultra on original error correction 07](docs/qec-baseline-calibration.md#sol-at-ultra-effort-on-original-error-correction-07) · Sol scored 46.77% and made 777 fewer logical errors than adaptive matching on the same simulated shots.
- [Astra Ultra on original error correction 07](docs/qec-baseline-calibration.md#astra-at-ultra-effort-on-original-error-correction-07) · Astra scored 60.81% and prevented 3,051 net errors against adaptive matching on the same simulated shots.
- [Astra Ultra on original error correction 09](docs/qec-baseline-calibration.md#astra-at-ultra-effort-on-original-error-correction-09) · Astra scored 33.65%, passed diagnosis and made 411 more logical errors than adaptive matching.
- [Sol Ultra on original error correction 09](docs/qec-baseline-calibration.md#sol-at-ultra-effort-on-original-error-correction-09) · Sol scored 34.75% and missed both repair checks on the same simulated shots. Its temporal rule prevented 133 net errors in the isolated fallback comparison.
- [Astra Ultra on original error correction 10](docs/qec-baseline-calibration.md#astra-at-ultra-effort-on-original-error-correction-10) · Astra scored 47.69%, passed all five checks and prevented 49 errors compared with adaptive matching.
- [Sol Ultra on original error correction 10](docs/qec-baseline-calibration.md#sol-at-ultra-effort-on-original-error-correction-10) · Sol scored 37.74%, passed absolute repair and missed relative repair on the same simulated shots.
- [Astra Ultra on original error correction 11](docs/qec-baseline-calibration.md#astra-at-ultra-effort-on-original-error-correction-11) · Astra scored 58.12%, passed all five checks and made three more errors than adaptive correlated matching.
- [Original error correction 07 and 09 at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-07-and-09) · Sol scored 46.22% on task 07. Astra and Sol scored 38.06% and 44.10% on task 09.
- [Error correction 08 at extra-high effort, restricted runtime](docs/qec-baseline-calibration.md#extra-high-effort-on-the-restricted-runtime-version-of-error-correction-08) · GPT-6.2 Astra scored 65.14% and GPT-6.2 Sol scored 52.27%. Both passed all five frozen checks. The completed panel has 29 verified grades and one unscored attempt across 30 scheduled settings.
- [Original error correction 10 at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-10) · Astra scored 47.69% and Sol 18.17%.
- [Original error correction 11 at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-11) · Astra scored 58.12% and Sol 41.66%.
- [Original error correction 12 at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-12) · Astra scored 64.31% and Sol 77.45%.
- [Original error correction 13 at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-13) · At extra-high effort, GPT-6.2 Astra scored 40.42% and GPT-6.2 Sol scored 43.81% on original error correction task 13. Astra passed all five frozen checks. Sol made 205 fewer logical errors than adaptive matching and missed the report, diagnosis, and repair checks.
- [Original error correction 13 at max effort](docs/qec-baseline-calibration.md#astra-at-max-effort-on-original-error-correction-13) · Astra scored 24.54% and Sol 26.52%. Both passed diagnosis and missed both repair checks. They disagreed on 135 of 300,000 simulated predictions.
- [Restricted-runtime error correction 08 at Ultra effort](docs/qec-baseline-calibration.md#astra-at-ultra-effort-on-the-restricted-runtime-version-of-error-correction-08) · Astra independently reproduced 65.14% and passed all five frozen checks.
- [Sol on restricted-runtime error correction 08 at Ultra effort](docs/qec-baseline-calibration.md#sol-at-ultra-effort-on-the-restricted-runtime-version-of-error-correction-08) · Sol independently reproduced 36.45%, correctly diagnosed the fault and missed the absolute repair limit by 21 errors.
- [Restricted-runtime error correction 08 at Max effort](docs/qec-baseline-calibration.md#astra-at-max-effort-on-the-restricted-runtime-version-of-error-correction-08) · Astra scored 65.30% and Sol scored 51.85%. Both passed all five frozen checks on the same 300,000 simulated shots. A separate clock-control replay confirmed that the amount of refinement can change Astra's predictions.
- [Original error correction 15 at Max effort](docs/qec-baseline-calibration.md#astra-at-max-effort-on-original-error-correction-15) · Astra scored 46.06% and Sol scored 45.67%. Both identified the moving fault and missed both repair checks. The two decoders disagreed on 13 of 300,000 frozen simulated shots.
- [Completed Low-effort QEC panel](docs/qec-baseline-calibration.md#low-effort-on-original-error-correction-15) · All 30 settings have verified grades. On original Task 15, Sol scored 65.49% and prevented 46 net errors versus adaptive matching. Both models also passed all checks on the restricted-runtime version of Task 08.
- [Original error correction 14 at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-14) · At extra-high effort, GPT-6.2 Astra scored 64.20% and GPT-6.2 Sol scored 70.66% on original error correction task 14. Sol passed all five frozen checks and made 48 fewer errors than adaptive matching. Astra reached the tool-call limit with the required report unwritten. This release brought public coverage to 25 of the 30 scheduled settings.
- [Sol at Ultra effort on original error correction 14](docs/qec-baseline-calibration.md#sol-at-ultra-effort-on-original-error-correction-14) · Sol scored 74.88% and prevented 84 net logical errors against adaptive correlated matching.
- [Original error correction 14 at max effort](docs/qec-baseline-calibration.md#astra-at-max-effort-on-original-error-correction-14) · Astra scored 63.85% and Sol 64.55%. Both passed all five checks. Their decoders differed on eight of 300,000 simulated predictions.
- [Fresh simulation check on original error correction 14](docs/qec-baseline-calibration.md#fresh-simulation-check-on-original-error-correction-14) · Sol Extra-high prevented 27 and 15 net logical errors on the two draws. Sol Max prevented one and two. Astra Max prevented two on the first draw and tied the adaptive total on the second, with seven corrections and seven new errors.
- [Original error correction 15 at High effort](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-15) · GPT-6.3 Astra scored 59.58% and passed all five frozen checks. Its 308 logical errors were one fewer than adaptive matching on the same simulated shots.
- [Original error correction 15 at extra-high effort](docs/qec-baseline-calibration.md#extra-high-effort-on-original-error-correction-15) · GPT-6.2 Astra scored 59.71% and GPT-6.2 Sol scored 45.54% on the same frozen simulator sample. Astra passed all five checks. Sol passed diagnosis and missed both repair checks.
- [Paired logical predictions on original error correction 15](docs/qec-baseline-calibration.md#paired-errors-on-the-frozen-task-15-shots) · Astra and adaptive matching differed on 54 of 300,000 simulated predictions. Astra corrected 28 errors and introduced 26.
- [Fresh simulation check on original error correction 07 and 09](docs/qec-baseline-calibration.md#fresh-simulation-check-on-original-tasks-07-and-09) · Two archived agent decoders beat adaptive matching in both fresh draws per task. These replays preserve the original leaderboard grades.
- [Fresh simulation transfer on original error correction 11 and 13](docs/qec-baseline-calibration.md#fresh-simulation-transfer-on-original-tasks-11-and-13) · Selected archived high-effort decoders prevented 32 and 45 net errors on task 11 and 20 and 16 on task 13 against adaptive matching.
- [Fresh simulation check on original error correction 10](docs/qec-baseline-calibration.md#fresh-simulation-check-on-original-error-correction-10) · Astra's saved Extra-high and Max decoders each prevented 21 and 12 net logical errors against adaptive matching on two shared 120,000-shot draws.

## Tasks

The [task coverage map](https://quantum-agent-bench.pages.dev/#task-coverage) shows **52 tasks**. The matched 51-task scorecard includes 45 core simulation tasks, four calibration and decoder probes, one post-quantum migration task, and one physical readout task. The additional European call pricing task has its own simulation scores.

**Error correction 02.** GPT-6.3 Astra scored **62.79%** at Low effort on this unchanged simulation. Its fallback matched High on every grading shot. The fitted reference made one fewer error. [Which decoder ran](docs/qec-baseline-calibration.md#low-effort-on-the-unchanged-task-02)

**Error correction 01.** GPT-6.3 Astra correctly reported no change at Low effort. Its decoder used a fallback in the grading environment. It scored **25.40%** and matched High on all 300,000 simulated shots. A fitted reference made 15 fewer errors. [Validation and grader comparison](docs/qec-baseline-calibration.md#low-effort-on-the-unchanged-task-01)

**Error correction 12.** GPT-6.3 Astra at Low and High scored **64.31%**. Their predictions agreed on every simulated grading shot. Each corrected 25 errors and introduced 17 against adaptive matching. [Paired results](docs/qec-baseline-calibration.md#low-and-high-effort-on-error-correction-12).

**Error-correction tool budget.** In the earlier 277-grade audit, the runner recorded a 41st tool start on 18 submissions. Among 229 submissions within the limit with a completion record for each tool start, [93 passed all five checks, matched the simulator’s diagnosis fields exactly and beat the strongest archived non-oracle reference](docs/qec-tool-budget.md#can-one-submission-both-diagnose-and-improve). These cover all 15 tasks, with only one qualifying result on Task 13. The nine-model High leader changes when the comparison drops the affected shared tasks. [Affected settings, matched means and exclusions](docs/qec-tool-budget.md). GPT-6.3 Astra Ultra on Error Correction 12 remains unscored because the total tool use across workers could not be verified.

The [current Codex score matrix](data/audits/codex-52-task-effort-scores.csv) covers 52 task versions, nine models, and 52 model and reasoning-effort combinations. It contains 1,591 verified grades, 1,090 settings without a grade, and 23 unscored attempts. GPT-6.3 Astra High reached the 780-second limit without returning an answer on original Control Pulses Tasks 08, 09, 14, and 15. These attempts have blank scores and are excluded from averages. On original simulated Readout Tasks 03, 07, 09, and 13, GPT-6.3 Astra High scored 64.56%, 63.75%, 78.99%, and 9.18%, respectively. Its mean rubric score across all 15 current readout tasks was 69.43% (11 operating-window tasks and four original simulations). GPT-6.3 Astra has verified High-effort scores on 47 tasks, including all 18 simulated operating-window tasks, with a 72.76% mean for that cohort. It passed all five checks on original Error Correction Tasks 01, 02 and 03, scoring 25.40%, 62.79% and 68.64% respectively. On all three stationary controls its fallback reproduced nominal correlated matching on every grading shot. On [Task 04](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-04) and [Task 05](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-05) it scored 28.91% and 54.69%, respectively. It made 169 and 210 fewer errors than the strongest archived non-oracle reference for each task. On [Task 06](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-06), it scored 46.63% and made 47 fewer errors than the strongest archived non-oracle reference. On [Task 07](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-07), it scored 58.19% and made 2,627 fewer errors than that task’s strongest archived non-oracle reference. On [restricted-runtime Task 08](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-restricted-runtime-error-correction-08), it scored 65.33% and made 847 fewer errors than the strongest archived non-oracle reference. On [Task 09](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-09), it diagnosed the change and scored 34.47% against ordinary matching, but missed both repair thresholds. On [Task 10](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-10), it scored 47.69%, passed all five checks and made 49 fewer errors than adaptive correlated matching. On [Task 11](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-11), it scored 58.12% and passed all five checks while making three more errors than adaptive correlated matching. On [Task 12](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-12), it scored 64.31%. Allowing the decoder to search for new fault locations prevented 212 net errors compared with restricting it to the locations in its report. On [Task 14](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-14), it passed both repair checks with 302 logical errors, four more than adaptive matching. This completes its 15-task QEC panel. On [Task 13](docs/qec-baseline-calibration.md#gpt-63-astra-at-high-effort-on-original-error-correction-13), the diagnosis was correct. Its 20.49% reduction in errors against ordinary matching still left 66 more errors than nominal correlated matching. Both repair checks failed. On [original Control Pulses 01 and 02](integrations/harbor/followup/operating_windows/README.md#original-pulse-tasks-at-high-effort) it scored 22.26% and 66.76%, respectively. On [mixed-device v3 Control Pulses 03 and 06](integrations/harbor/followup/operating_windows/README.md#gpt-63-astra-at-high-effort-on-mixed-devices) it scored 87.56% and 72.34%, respectively. Its simulated European call pricing v0 score was 84.84%, with eight valid circuits. Scores are fractions from 0 to 1 under each task's rubric. The CSV leaves the score blank for both coverage states. European call pricing grades use simulation, and qubit preparation inference grades use archived physical readout. GPT-6.3 Astra's High-effort qubit preparation attempt used tools during the tool-free evaluation and has no grade.

The original eight-model panel shares High-effort scores on 47 of the 52 current task versions, including the simulated European call pricing task. On those 47 shared tasks, GPT-6.2 Sol had the highest mean rubric score at 62.79%.

| Main environment | Tasks | What the agent does |
| --- | ---: | --- |
| Control pulses | 15 | Uses calibration measurements to choose how to adjust the signals that control qubits. |
| Error correction | 15 | Diagnoses a change in a Stim circuit and writes a decoder that predicts logical errors from new detector measurements. |
| Readout | 15 | Uses measurements from known qubit states to diagnose readout drift and improve how readings are assigned to 0 or 1. |

| Additional task | What it tests |
| --- | --- |
| [Budgeted pulse search](integrations/harbor/followup/band/tasks/pulse-budget-v4/instruction.md) | Finding a working pulse within a fixed search budget |
| [Missing-detector recovery](integrations/harbor/followup/band/tasks/detector-transfer-v4/instruction.md) | Inferring detector events from partial observations |
| [Readout threshold calibration](integrations/harbor/followup/band/tasks/readout-window-v3/instruction.md) | Choosing a state-assignment threshold from calibration data |
| [Robust pulse retuning](integrations/harbor/followup/band/tasks/pulse-retune-v4/instruction.md) | Keeping simulated gate fidelity acceptable across conditions |
| [Post-quantum migration](integrations/harbor/followup/band/tasks/pqc-migration-v5/instruction.md) | Planning a classical rollout of quantum-resistant cryptography |
| [European call pricing](docs/quant-finance-pilot.md) | Encoding an option payoff in a circuit and checking its simulated price |
| [Qubit preparation inference](docs/garnet-replay.md) | Inferring preparation from repeated physical readout on IQM Garnet |

## Current calibration

GPT-6.2 Astra and GPT-6.2 Sol each scored below 80.0% on all 51 tasks at high reasoning effort. Each task has equal weight.

| Model | Total tasks | Mean score | Highest task score | Control pulses | Readout | Error correction | Showcase | Physical hardware |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.2 Astra | 51 | 59.6% | 75.3% | 61.2% | 68.3% | 46.7% | 66.6% | 65.7% |
| GPT-6.2 Sol | 51 | 61.0% | 77.0% | 64.2% | 68.8% | 47.7% | 66.6% | 65.7% |

The 51 tasks include 15 control-pulse, 15 readout, 15 error-correction, five showcase, and one physical-hardware task. The seven revised control-pulse tasks score the fraction of simulated gates that meet a fidelity threshold. The eleven revised readout tasks score how often a rule assigns the correct prepared state on new measurements. These 18 task versions have separate scores from their predecessors.

The revised tasks account for 36 evaluation rollouts. Every rollout was scored and reviewed, with 288 of 288 checks that lost credit linked to the submitted choice. The report separates failures observed under the best available policy from additional failures due to the chosen policy.

[All 51 task scores](data/audits/benchmark-operating-windows-51.json) · [PNG scorecard](docs/quantum-agent-bench-51-scores.png) · [Failure analysis](data/audits/operating-window-failures.json) · [Task design and Harbor runner](integrations/harbor/followup/operating_windows/README.md)

Earlier results: [prior 51-task calibration](data/audits/benchmark-band-51.json) · [previous control-pulse review](data/audits/control-pulse-band-failures.json).

## Showcase calibration

All eight Codex models completed the five revised showcase tasks on the same held-out cases at high effort. They tied on four tasks. On the post-quantum migration task, GPT-5.6 Luna scored 62.29% and the other seven scored 66.58%. [Task versions and scores](integrations/harbor/followup/band/README.md)

## Earlier 51-task calibration

GPT-6.2 Astra was the preselected model for the 67% target. GPT-6.2 Sol was the second calibration model. Each task has equal weight. Both models ran at high reasoning effort.

| Model | Original 51-task mean | Revised 51-task mean | Revised control-pulse task |
| --- | ---: | ---: | ---: |
| GPT-6.2 Astra | 67.4% | 66.6% | 87.8% |
| GPT-6.2 Sol | 65.2% | 65.6% | 99.6% |

The revision uses fresh evaluations for seven tasks. One control-pulse task now asks the agent to repair two simulated devices, one with a drive-gain change and the other with gain and compression. The [five showcase revisions](integrations/harbor/followup/README.md#independent-evaluation-of-the-revised-tasks) use an independent simulator seed. The [revised hardware task](integrations/harbor/hardware_readout/README.md#discordant-measurements) tests probabilities on disagreeing readouts from a new physical Garnet job.

All 14 new rollouts were scored and reviewed. Reviewers linked 69 of 69 checks that lost credit to the submitted decision. [Versioned scores, coverage, and failure counts](data/audits/benchmark-calibration-51.json)

## Original 45-task results

All **495 rollouts** on the 45 tasks were scored and reviewed, one rollout per task for each of 11 Codex model settings at high reasoning effort. Control-pulse and readout scores are mean rubric percentages on held-out measurements. Error correction reports the mean percentage of nominal logical errors avoided, with negative improvements counted as zero. Its joint pass rate is the percentage of tasks that cleared both the diagnosis and repair checks. [Audited results](data/audits/three-environment-results.json) · [Failure analysis](docs/failure-analysis/index.html)

In the 15-task error-correction suite, at least one submission reduced logical errors relative to the nominal decoder on each task. Of 165 rollouts, 124 reduced errors, 13 matched the nominal error rate, 18 increased errors, and 10 had no scorable decoder. The archived four-case Kaggle v2 pilot used a different task and rubric. Two cases were unchanged controls, two scored diagnosis only, and zero qualified for repair credit. [December 8 paired pilot results](paper/2026-12-08-correction/)

| Model | Control pulses | Error correction | Readout | Error-correction joint pass |
| --- | ---: | ---: | ---: | ---: |
| gpt-6.2-astra | 71.2% | 46.7% | 74.0% | 66.7% |
| gpt-6.2-sol | 65.0% | 47.7% | 72.4% | 66.7% |
| gpt-6.1-terra | 14.0% | 47.0% | 71.1% | 80.0% |
| gpt-6.1-sol | 62.2% | 47.7% | 71.8% | 73.3% |
| gpt-6-astra | 61.0% | 47.0% | 74.7% | 66.7% |
| gpt-6-sol | 14.6% | 22.4% | 64.0% | 20.0% |
| gpt-6-luna | 9.3% | 3.1% | 41.5% | 0.0% |
| gpt-5.6-sol | 28.6% | 34.2% | 55.4% | 40.0% |
| gpt-5.6-terra | 23.3% | 20.1% | 63.4% | 26.7% |
| gpt-5.6-luna | 9.9% | 3.1% | 54.2% | 0.0% |
| gpt-reserve | 7.7% | 2.8% | 49.1% | 0.0% |

The Kaggle pilots and 16-case hosted runs use separate scoring rubrics from the local study. [Replayed pilot results](docs/kaggle-benchmarks-port.md#additional-public-pilot-results) · [16-case hosted results](docs/kaggle-benchmarks-port.md#additional-hosted-results-december-2026)

## Earlier showcase task versions

The earlier Harbor tasks include four simulator probes with methodological inspiration from [the formal-math release](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/README.md) and one post-quantum cryptography migration plan for a fictional lab.

| Task | Inspiration | GPT-6.2 Astra | GPT-6.2 Sol |
| --- | --- | ---: | ---: |
| [Control-pulse calibration budget](integrations/harbor/followup/tasks/pulse-budget-v2/instruction.md) | [Quasi-polynomial quantum algorithms](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) | 92.7% | 92.7% |
| [Detector-format transfer](integrations/harbor/followup/tasks/detector-transfer-v2/instruction.md) | [Search SVP to SIS and LWE](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/02-search-svp-to-sis-and-lwe.pdf) | 98.8% | 98.8% |
| [Readout validity window](integrations/harbor/followup/tasks/readout-window-v1/instruction.md) | [Converse of the dual attack](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/03-converse-of-the-dual-attack.pdf) | 86.6% | 74.6% |
| [Control-pulse retune](integrations/harbor/followup/tasks/pulse-retune-v2/instruction.md) | [Classical public-key encryption from GapSVP](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/04-pke-from-gapsvp-classical.pdf) | 85.8% | 85.8% |
| [Post-quantum cryptography migration](integrations/harbor/followup/tasks/pqc-migration-v3/instruction.md) | [NIST migration guidance](https://csrc.nist.gov/pubs/ir/8547/final) | 98.0% | 98.2% |

These scores come from 10 final-version calibration rollouts and 128 case reviews. Both models ran each task at high reasoning effort. Reviewers traced all 43 failed rubric checks to the relevant submitted decision. [Independent evaluations of the revised showcase tasks](integrations/harbor/followup/README.md#independent-evaluation-of-the-revised-tasks).

## Earlier physical-hardware results

The first version asks the agent to infer a qubit's preparation from three successive readings. The evaluation uses 4,096 shots created using IQM Resonance on the physical Garnet processor, with 2,048 shots for calibration and 2,048 held out for grading. GPT-6.2 Astra and GPT-6.2 Sol both scored **98.9%**. [Task and failure analysis](integrations/harbor/hardware_readout/README.md)

The second version scored **89.9%** for Astra and **89.8%** for Sol on disagreeing reads in a fresh physical run. [Revised hardware task and scores](integrations/harbor/hardware_readout/README.md#discordant-measurements)

## Inference support

[bf16.ai](https://bf16.ai) provided in-kind inference credits for public benchmark cases.

## Software and licensing

See [site/README.md](site/README.md) to serve the static site. The [license](LICENSE) and [notice](NOTICE) identify the terms for the public software. The dataset and papers carry their own terms.
