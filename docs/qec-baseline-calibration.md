# Error-correction baseline and difficulty check

Can an agent diagnose a change and reduce logical errors on unseen measurements?
For each task, the grader tests the submitted decoders on the same simulated shots.
A correct diagnosis alone does not guarantee a better decoder.

## Key comparisons

- **Reading a score.** GPT-6.3 Astra High scored 28.91% on Task 04 and saved 169 errors against the stronger reference. At 64.55% on Task 14 it made four more. [Why one cutoff misclassifies at least 82 of 300 grades](qec-score-cutoff.md)
- **Equal scores.** Three submissions each made 1,669 logical errors on Task 06. On six of 300,000 shots, one decoder disagreed with the other two. [Compare their predictions](qec-baselines.md#where-the-task-06-submissions-disagreed)
- **Model selection.** On 11 simulations with changed noise, at least one of seven high-effort models beat the strongest archived non-oracle decoder on each task. No single model won more than seven. [Selection test](qec-baselines.md#choosing-a-model-without-using-the-target-score)
- **Reference choice.** On ten simulated tasks, 44 of 195 submissions beat fitted matching and lost to offline adaptive matching on the same shots. The references use different inputs, so the comparison cannot isolate an algorithmic advantage. [Compare the inputs and errors](qec-baselines.md#when-does-the-reference-change-the-answer)
- **Task 10.** GPT-6.3 Astra Medium and High tied at 47.69%. [See which errors changed](#where-did-the-tied-decoders-differ-on-task-10)
- **Task 09.** GPT-6.2 Astra Medium and GPT-6.3 Astra Low each made 3,769 errors. They disagreed on 216 shots and each got 108 of those right. Both model version and effort differed. [Compare the shared mistakes](qec-repairs.md#which-errors-did-the-two-tied-submissions-share)
- **Task 08.** GPT-6.3 Astra Medium corrected 96 Low errors and introduced 92 on the same 300,000 simulated shots. [Compare the paired predictions and recovery checks](qec-baselines.md#which-predictions-changed-on-task-08)
- **Task 07.** GPT-6.3 Astra’s Medium decoder made 680 fewer errors than the strongest archived reference. When we removed neighboring shots from its choice of matching model, it made 310 more. [Compare the three windows](qec-baselines.md#what-changed-on-task-07-at-medium-effort)
- **Task 06.** At Medium effort, GPT-6.3 Astra’s fallback decoder made 48 fewer errors than the strongest archived reference on 300,000 simulated shots. [Check which method ran](qec-baselines.md#which-decoder-ran-on-task-06-at-medium-effort)
- **Joint success.** In the earlier snapshot of 296 grades, 248 met the tool and logging checks. Of those, 102 passed the required checks, matched the diagnosis fields and beat the strongest archived non-oracle reference. [Eligibility and results](qec-diagnosis.md#how-often-did-two-models-diagnose-and-improve)
- **Passing repairs.** On Task 05, two High-effort submissions diagnosed the same change correctly and passed all five checks. One made 453 fewer errors than fitted pairwise matching and the other made 329 more. [Compare the repairs](qec-diagnosis.md#can-a-passing-decoder-lose-to-a-stronger-reference)
- **Execution limits.** The earlier 277-grade audit used a different snapshot. [Tool counts and exclusions](qec-tool-budget.md)

[Study guide](README.md) · [Failure analysis](failure-taxonomy.md) · [Calibration history](score-history.md)

## Audit records

Choose a study or expand its list of individual checks. Earlier links point to the corresponding check below.

**[Development cases and earlier decoder audits](qec-calibration.md)**

<details>
<summary>Individual checks</summary>

- <a id="initial-development-check"></a>[Initial development check](qec-calibration.md#initial-development-check)
- <a id="harder-six-case-development-check"></a>[Harder six-case development check](qec-calibration.md#harder-six-case-development-check)
- <a id="frozen-12-case-follow-up"></a>[Frozen 12-case follow-up](qec-calibration.md#frozen-12-case-follow-up)
- <a id="medium-effort-executable-decoder-audit"></a>[Medium-effort executable decoder audit](qec-calibration.md#medium-effort-executable-decoder-audit)
- <a id="simulator-data-provenance"></a>[Simulator data provenance](qec-calibration.md#simulator-data-provenance)
- <a id="archived-medium-effort-qec-task-scores"></a>[Archived medium-effort QEC task scores](qec-calibration.md#archived-medium-effort-qec-task-scores)
- <a id="archived-high-effort-executable-decoder-audit"></a>[Archived high-effort executable decoder audit](qec-calibration.md#archived-high-effort-executable-decoder-audit)

</details>

**[Baseline strength and model selection](qec-baselines.md)**

<details>
<summary>Individual checks</summary>

- <a id="retrospective-comparison-with-the-best-available-reference"></a>[Retrospective comparison with the best available reference](qec-baselines.md#retrospective-comparison-with-the-best-available-reference)
- <a id="matched-baseline-audit-across-reasoning-efforts"></a>[Matched baseline audit across reasoning efforts](qec-baselines.md#matched-baseline-audit-across-reasoning-efforts)
- <a id="baseline-comparison-on-the-current-qec-versions"></a>[Baseline comparison on the current QEC versions](qec-baselines.md#baseline-comparison-on-the-current-qec-versions)
- <a id="headroom-by-current-qec-task"></a>[Headroom by current QEC task](qec-baselines.md#headroom-by-current-qec-task)
- <a id="how-many-improvements-are-distinguishable"></a>[How many improvements are distinguishable?](qec-baselines.md#how-many-improvements-are-distinguishable)
- <a id="choosing-a-model-without-using-the-target-score"></a>[Choosing a model without using the target score](qec-baselines.md#choosing-a-model-without-using-the-target-score)
- <a id="what-changes-with-a-stronger-baseline"></a>[What changes with a stronger baseline?](qec-baselines.md#what-changes-with-a-stronger-baseline)
- <a id="when-a-correct-diagnosis-falls-short-of-repair"></a>[When a correct diagnosis falls short of repair](qec-baselines.md#when-a-correct-diagnosis-falls-short-of-repair)
- <a id="same-decoder-predictions-different-report-checks"></a>[Same decoder predictions, different report checks](qec-baselines.md#same-decoder-predictions-different-report-checks)
- <a id="when-equal-scores-hide-different-predictions"></a>[When equal scores hide different predictions](qec-baselines.md#when-equal-scores-hide-different-predictions)
- <a id="how-often-a-repair-beats-stronger-baselines"></a>[How often a repair beats stronger baselines](qec-baselines.md#how-often-a-repair-beats-stronger-baselines)
- <a id="fresh-simulation-check-on-original-tasks-07-and-09"></a>[Fresh simulation check on original tasks 07 and 09](qec-baselines.md#fresh-simulation-check-on-original-tasks-07-and-09)
- <a id="fresh-simulation-transfer-on-original-tasks-11-and-13"></a>[Fresh simulation transfer on original tasks 11 and 13](qec-baselines.md#fresh-simulation-transfer-on-original-tasks-11-and-13)

</details>

**[Changes in repair quality across effort levels](qec-repairs.md)**

<details>
<summary>Individual checks</summary>

- <a id="which-repairs-changed-between-low-and-high-effort"></a>[Which repairs changed between Low and High effort?](qec-repairs.md#which-repairs-changed-between-low-and-high-effort)
- <a id="task-15-on-the-same-shots"></a>[Task 15 on the same shots](qec-repairs.md#task-15-on-the-same-shots)
- <a id="how-much-did-shot-order-matter-on-task-14"></a>[How much did shot order matter on Task 14?](qec-repairs.md#how-much-did-shot-order-matter-on-task-14)
- <a id="what-changed-the-repair-on-task-13"></a>[What changed the repair on Task 13?](qec-repairs.md#what-changed-the-repair-on-task-13)
- <a id="how-similar-were-the-task-11-decoders"></a>[How similar were the Task 11 decoders?](qec-repairs.md#how-similar-were-the-task-11-decoders)
- <a id="did-tied-decoders-make-the-same-mistakes-on-task-10"></a>[Did tied decoders make the same mistakes on Task 10?](qec-repairs.md#did-tied-decoders-make-the-same-mistakes-on-task-10)
- <a id="where-did-task-09-lose-ground"></a>[Where did Task 09 lose ground?](qec-repairs.md#where-did-task-09-lose-ground)
- <a id="what-improved-on-task-08"></a>[What improved on Task 08?](qec-repairs.md#what-improved-on-task-08)
- <a id="paired-results-on-the-frozen-test"></a>[Paired results on the frozen test](qec-repairs.md#paired-results-on-the-frozen-test)
- <a id="low-and-high-effort-on-task-07"></a>[Low and High effort on Task 07](qec-repairs.md#low-and-high-effort-on-task-07)
- <a id="what-did-the-grader-execute"></a>[What did the grader execute?](qec-repairs.md#what-did-the-grader-execute)
- <a id="how-much-did-temporal-context-help"></a>[How much did temporal context help?](qec-repairs.md#how-much-did-temporal-context-help)
- <a id="low-and-high-effort-on-task-06"></a>[Low and High effort on Task 06](qec-repairs.md#low-and-high-effort-on-task-06)
- <a id="does-the-choice-of-neighboring-shots-matter"></a>[Does the choice of neighboring shots matter?](qec-repairs.md#does-the-choice-of-neighboring-shots-matter)
- <a id="low-effort-on-task-05"></a>[Low effort on Task 05](qec-repairs.md#low-effort-on-task-05)
- <a id="can-one-fitted-rate-match-the-task-04-result"></a>[Can one fitted rate match the Task 04 result?](qec-repairs.md#can-one-fitted-rate-match-the-task-04-result)
- <a id="does-the-same-assumption-work-on-other-tasks"></a>[Does the same assumption work on other tasks?](qec-repairs.md#does-the-same-assumption-work-on-other-tasks)
- <a id="low-effort-on-task-04"></a>[Low effort on Task 04](qec-repairs.md#low-effort-on-task-04)

</details>

**[Diagnosis, repair and fallback decoders](qec-diagnosis.md)**

<details>
<summary>Individual checks</summary>

- <a id="how-often-did-two-models-diagnose-and-improve"></a>[How often did two models diagnose and improve?](qec-diagnosis.md#how-often-did-two-models-diagnose-and-improve)
- <a id="do-two-models-qualify-at-the-same-effort"></a>[Do two models qualify at the same effort?](qec-diagnosis.md#do-two-models-qualify-at-the-same-effort)
- <a id="extra-high-effort-on-the-unchanged-task-03"></a>[Extra High effort on the unchanged Task 03](qec-diagnosis.md#extra-high-effort-on-the-unchanged-task-03)
- <a id="which-decoder-ran-on-task-03-at-medium-effort"></a>[Which decoder ran on Task 03 at Medium effort?](qec-diagnosis.md#which-decoder-ran-on-task-03-at-medium-effort)
- <a id="low-effort-on-the-unchanged-task-03"></a>[Low effort on the unchanged Task 03](qec-diagnosis.md#low-effort-on-the-unchanged-task-03)
- <a id="which-decoder-ran-on-task-02-at-medium-effort"></a>[Which decoder ran on Task 02 at Medium effort?](qec-diagnosis.md#which-decoder-ran-on-task-02-at-medium-effort)
- <a id="extra-high-effort-on-the-unchanged-task-02"></a>[Extra High effort on the unchanged Task 02](qec-diagnosis.md#extra-high-effort-on-the-unchanged-task-02)
- <a id="low-effort-on-the-unchanged-task-02"></a>[Low effort on the unchanged Task 02](qec-diagnosis.md#low-effort-on-the-unchanged-task-02)
- <a id="which-decoder-ran-on-task-01-at-medium-effort"></a>[Which decoder ran on Task 01 at Medium effort?](qec-diagnosis.md#which-decoder-ran-on-task-01-at-medium-effort)
- <a id="low-effort-on-the-unchanged-task-01"></a>[Low effort on the unchanged Task 01](qec-diagnosis.md#low-effort-on-the-unchanged-task-01)
- <a id="low-and-high-effort-on-error-correction-12"></a>[Low and High effort on Error Correction 12](qec-diagnosis.md#low-and-high-effort-on-error-correction-12)

</details>

**[High effort on tasks 01 to 12](qec-high.md)**

<details>
<summary>Individual checks</summary>

- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-12"></a>[GPT-6.3 Astra at High effort on original error correction 12](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-12)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-11"></a>[GPT-6.3 Astra at High effort on original error correction 11](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-11)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-10"></a>[GPT-6.3 Astra at High effort on original error correction 10](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-10)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-09"></a>[GPT-6.3 Astra at High effort on original error correction 09](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-09)
- <a id="gpt-63-astra-at-high-effort-on-restricted-runtime-error-correction-08"></a>[GPT-6.3 Astra at High effort on restricted-runtime error correction 08](qec-high.md#gpt-63-astra-at-high-effort-on-restricted-runtime-error-correction-08)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-07"></a>[GPT-6.3 Astra at High effort on original error correction 07](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-07)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-06"></a>[GPT-6.3 Astra at High effort on original error correction 06](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-06)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-05"></a>[GPT-6.3 Astra at High effort on original error correction 05](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-05)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-04"></a>[GPT-6.3 Astra at High effort on original error correction 04](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-04)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-03"></a>[GPT-6.3 Astra at High effort on original error correction 03](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-03)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-02"></a>[GPT-6.3 Astra at High effort on original error correction 02](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-02)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-01"></a>[GPT-6.3 Astra at High effort on original error correction 01](qec-high.md#gpt-63-astra-at-high-effort-on-original-error-correction-01)
- <a id="max-effort-on-original-error-correction-01"></a>[Max effort on original error correction 01](qec-high.md#max-effort-on-original-error-correction-01)

</details>

**[Stationary controls and tasks 04 to 06](qec-controls.md)**

<details>
<summary>Individual checks</summary>

- <a id="ultra-effort-on-original-error-correction-01"></a>[Ultra effort on original error correction 01](qec-controls.md#ultra-effort-on-original-error-correction-01)
- <a id="astra-at-low-effort-on-original-error-correction-01"></a>[Astra at Low effort on original error correction 01](qec-controls.md#astra-at-low-effort-on-original-error-correction-01)
- <a id="sol-at-low-effort-on-original-error-correction-01"></a>[Sol at Low effort on original error correction 01](qec-controls.md#sol-at-low-effort-on-original-error-correction-01)
- <a id="fresh-stationary-replay-on-original-error-correction-01"></a>[Fresh stationary replay on original error correction 01](qec-controls.md#fresh-stationary-replay-on-original-error-correction-01)
- <a id="max-effort-on-original-error-correction-02"></a>[Max effort on original error correction 02](qec-controls.md#max-effort-on-original-error-correction-02)
- <a id="ultra-effort-on-original-error-correction-02"></a>[Ultra effort on original error correction 02](qec-controls.md#ultra-effort-on-original-error-correction-02)
- <a id="astra-at-low-effort-on-original-error-correction-02"></a>[Astra at Low effort on original error correction 02](qec-controls.md#astra-at-low-effort-on-original-error-correction-02)
- <a id="sol-at-low-effort-on-original-error-correction-02"></a>[Sol at Low effort on original error correction 02](qec-controls.md#sol-at-low-effort-on-original-error-correction-02)
- <a id="fresh-stationary-replay-on-original-error-correction-02"></a>[Fresh stationary replay on original error correction 02](qec-controls.md#fresh-stationary-replay-on-original-error-correction-02)
- <a id="max-effort-on-original-error-correction-03"></a>[Max effort on original error correction 03](qec-controls.md#max-effort-on-original-error-correction-03)
- <a id="astra-at-ultra-effort-on-original-error-correction-03"></a>[Astra at Ultra effort on original error correction 03](qec-controls.md#astra-at-ultra-effort-on-original-error-correction-03)
- <a id="astra-at-low-effort-on-original-error-correction-03"></a>[Astra at Low effort on original error correction 03](qec-controls.md#astra-at-low-effort-on-original-error-correction-03)
- <a id="sol-at-low-effort-on-original-error-correction-03"></a>[Sol at Low effort on original error correction 03](qec-controls.md#sol-at-low-effort-on-original-error-correction-03)
- <a id="sol-at-ultra-effort-on-original-error-correction-03"></a>[Sol at Ultra effort on original error correction 03](qec-controls.md#sol-at-ultra-effort-on-original-error-correction-03)
- <a id="fresh-simulation-replay-on-original-error-correction-03"></a>[Fresh simulation replay on original error correction 03](qec-controls.md#fresh-simulation-replay-on-original-error-correction-03)
- <a id="extra-high-effort-on-three-original-stationary-controls"></a>[Extra-high effort on three original stationary controls](qec-controls.md#extra-high-effort-on-three-original-stationary-controls)
- <a id="extra-high-effort-on-original-error-correction-04"></a>[Extra-high effort on original error correction 04](qec-controls.md#extra-high-effort-on-original-error-correction-04)
- <a id="what-produced-the-improvement-on-task-04"></a>[What produced the improvement on task 04](qec-controls.md#what-produced-the-improvement-on-task-04)
- <a id="max-effort-on-original-error-correction-04"></a>[Max effort on original error correction 04](qec-controls.md#max-effort-on-original-error-correction-04)
- <a id="astra-at-low-effort-on-original-error-correction-04"></a>[Astra at Low effort on original error correction 04](qec-controls.md#astra-at-low-effort-on-original-error-correction-04)
- <a id="sol-at-low-effort-on-original-error-correction-04"></a>[Sol at Low effort on original error correction 04](qec-controls.md#sol-at-low-effort-on-original-error-correction-04)
- <a id="astra-at-ultra-effort-on-original-error-correction-04"></a>[Astra at Ultra effort on original error correction 04](qec-controls.md#astra-at-ultra-effort-on-original-error-correction-04)
- <a id="sol-at-ultra-effort-and-paired-replay-on-original-error-correction-04"></a>[Sol at Ultra effort and paired replay on original error correction 04](qec-controls.md#sol-at-ultra-effort-and-paired-replay-on-original-error-correction-04)
- <a id="fresh-simulator-draws-for-task-04"></a>[Fresh simulator draws for task 04](qec-controls.md#fresh-simulator-draws-for-task-04)
- <a id="low-effort-on-original-error-correction-05"></a>[Low effort on original error correction 05](qec-controls.md#low-effort-on-original-error-correction-05)
- <a id="extra-high-effort-on-original-error-correction-05"></a>[Extra-high effort on original error correction 05](qec-controls.md#extra-high-effort-on-original-error-correction-05)
- <a id="max-effort-on-original-error-correction-05"></a>[Max effort on original error correction 05](qec-controls.md#max-effort-on-original-error-correction-05)
- <a id="sol-at-ultra-effort-on-original-error-correction-05"></a>[Sol at Ultra effort on original error correction 05](qec-controls.md#sol-at-ultra-effort-on-original-error-correction-05)
- <a id="astra-at-ultra-effort-and-paired-replay-on-original-error-correction-05"></a>[Astra at Ultra effort and paired replay on original error correction 05](qec-controls.md#astra-at-ultra-effort-and-paired-replay-on-original-error-correction-05)
- <a id="fresh-simulator-draws-for-task-05"></a>[Fresh simulator draws for task 05](qec-controls.md#fresh-simulator-draws-for-task-05)
- <a id="sol-at-low-effort-on-original-error-correction-06"></a>[Sol at Low effort on original error correction 06](qec-controls.md#sol-at-low-effort-on-original-error-correction-06)
- <a id="astra-at-low-effort-on-original-error-correction-06"></a>[Astra at Low effort on original error correction 06](qec-controls.md#astra-at-low-effort-on-original-error-correction-06)
- <a id="max-effort-on-original-error-correction-06"></a>[Max effort on original error correction 06](qec-controls.md#max-effort-on-original-error-correction-06)
- <a id="extra-high-effort-on-original-error-correction-06"></a>[Extra-high effort on original error correction 06](qec-controls.md#extra-high-effort-on-original-error-correction-06)
- <a id="astra-at-ultra-effort-on-original-error-correction-06"></a>[Astra at Ultra effort on original error correction 06](qec-controls.md#astra-at-ultra-effort-on-original-error-correction-06)
- <a id="fresh-simulator-draws-for-task-06-at-max-effort"></a>[Fresh simulator draws for task 06 at Max effort](qec-controls.md#fresh-simulator-draws-for-task-06-at-max-effort)
- <a id="earlier-shot-context-on-task-06"></a>[Earlier-shot context on task 06](qec-controls.md#earlier-shot-context-on-task-06)
- <a id="sol-at-ultra-effort-on-original-error-correction-06"></a>[Sol at Ultra effort on original error correction 06](qec-controls.md#sol-at-ultra-effort-on-original-error-correction-06)

</details>

**[Low effort and tests on tasks 07 to 09](qec-low.md)**

<details>
<summary>Individual checks</summary>

- <a id="low-effort-on-the-restricted-runtime-version-of-error-correction-08"></a>[Low effort on the restricted runtime version of error correction 08](qec-low.md#low-effort-on-the-restricted-runtime-version-of-error-correction-08)
- <a id="low-effort-on-original-error-correction-15"></a>[Low effort on original error correction 15](qec-low.md#low-effort-on-original-error-correction-15)
- <a id="low-effort-on-original-error-correction-14"></a>[Low effort on original error correction 14](qec-low.md#low-effort-on-original-error-correction-14)
- <a id="low-effort-on-original-error-correction-13"></a>[Low effort on original error correction 13](qec-low.md#low-effort-on-original-error-correction-13)
- <a id="low-effort-on-original-error-correction-12"></a>[Low effort on original error correction 12](qec-low.md#low-effort-on-original-error-correction-12)
- <a id="low-effort-on-original-error-correction-11"></a>[Low effort on original error correction 11](qec-low.md#low-effort-on-original-error-correction-11)
- <a id="low-effort-on-original-error-correction-10"></a>[Low effort on original error correction 10](qec-low.md#low-effort-on-original-error-correction-10)
- <a id="low-effort-on-original-error-correction-09"></a>[Low effort on original error correction 09](qec-low.md#low-effort-on-original-error-correction-09)
- <a id="sol-at-low-effort-on-original-error-correction-07"></a>[Sol at Low effort on original error correction 07](qec-low.md#sol-at-low-effort-on-original-error-correction-07)
- <a id="astra-at-low-effort-on-original-error-correction-07"></a>[Astra at Low effort on original error correction 07](qec-low.md#astra-at-low-effort-on-original-error-correction-07)
- <a id="max-effort-on-original-error-correction-07"></a>[Max effort on original error correction 07](qec-low.md#max-effort-on-original-error-correction-07)
- <a id="sol-at-ultra-effort-on-original-error-correction-07"></a>[Sol at Ultra effort on original error correction 07](qec-low.md#sol-at-ultra-effort-on-original-error-correction-07)
- <a id="astra-at-ultra-effort-on-original-error-correction-07"></a>[Astra at Ultra effort on original error correction 07](qec-low.md#astra-at-ultra-effort-on-original-error-correction-07)
- <a id="astra-at-ultra-effort-on-original-error-correction-09"></a>[Astra at Ultra effort on original error correction 09](qec-low.md#astra-at-ultra-effort-on-original-error-correction-09)
- <a id="sol-at-ultra-effort-on-original-error-correction-09"></a>[Sol at Ultra effort on original error correction 09](qec-low.md#sol-at-ultra-effort-on-original-error-correction-09)
- <a id="max-effort-on-original-error-correction-09"></a>[Max effort on original error correction 09](qec-low.md#max-effort-on-original-error-correction-09)
- <a id="extra-high-effort-on-original-error-correction-07-and-09"></a>[Extra-high effort on original error correction 07 and 09](qec-low.md#extra-high-effort-on-original-error-correction-07-and-09)
- <a id="sol-at-max-effort-on-the-restricted-runtime-version-of-error-correction-08"></a>[Sol at Max effort on the restricted runtime version of error correction 08](qec-low.md#sol-at-max-effort-on-the-restricted-runtime-version-of-error-correction-08)
- <a id="astra-at-max-effort-on-the-restricted-runtime-version-of-error-correction-08"></a>[Astra at Max effort on the restricted runtime version of error correction 08](qec-low.md#astra-at-max-effort-on-the-restricted-runtime-version-of-error-correction-08)
- <a id="astra-at-ultra-effort-on-the-restricted-runtime-version-of-error-correction-08"></a>[Astra at Ultra effort on the restricted runtime version of error correction 08](qec-low.md#astra-at-ultra-effort-on-the-restricted-runtime-version-of-error-correction-08)
- <a id="sol-at-ultra-effort-on-the-restricted-runtime-version-of-error-correction-08"></a>[Sol at Ultra effort on the restricted runtime version of error correction 08](qec-low.md#sol-at-ultra-effort-on-the-restricted-runtime-version-of-error-correction-08)
- <a id="extra-high-effort-on-the-restricted-runtime-version-of-error-correction-08"></a>[Extra-high effort on the restricted runtime version of error correction 08](qec-low.md#extra-high-effort-on-the-restricted-runtime-version-of-error-correction-08)

</details>

**[Decoder comparisons on tasks 10 to 15](qec-moving.md)**

<details>
<summary>Individual checks</summary>

- <a id="astra-at-ultra-effort-on-original-error-correction-10"></a>[Astra at Ultra effort on original error correction 10](qec-moving.md#astra-at-ultra-effort-on-original-error-correction-10)
- <a id="sol-at-ultra-effort-on-original-error-correction-10"></a>[Sol at Ultra effort on original error correction 10](qec-moving.md#sol-at-ultra-effort-on-original-error-correction-10)
- <a id="max-effort-on-original-error-correction-10"></a>[Max effort on original error correction 10](qec-moving.md#max-effort-on-original-error-correction-10)
- <a id="astra-at-ultra-effort-on-original-error-correction-11"></a>[Astra at Ultra effort on original error correction 11](qec-moving.md#astra-at-ultra-effort-on-original-error-correction-11)
- <a id="sol-at-ultra-effort-on-original-error-correction-11"></a>[Sol at Ultra effort on original error correction 11](qec-moving.md#sol-at-ultra-effort-on-original-error-correction-11)
- <a id="max-effort-on-original-error-correction-11"></a>[Max effort on original error correction 11](qec-moving.md#max-effort-on-original-error-correction-11)
- <a id="extra-high-effort-on-original-error-correction-10"></a>[Extra-high effort on original error correction 10](qec-moving.md#extra-high-effort-on-original-error-correction-10)
- <a id="fresh-simulation-check-on-original-error-correction-10"></a>[Fresh simulation check on original error correction 10](qec-moving.md#fresh-simulation-check-on-original-error-correction-10)
- <a id="extra-high-effort-on-original-error-correction-11"></a>[Extra-high effort on original error correction 11](qec-moving.md#extra-high-effort-on-original-error-correction-11)
- <a id="extra-high-effort-on-original-error-correction-12"></a>[Extra-high effort on original error correction 12](qec-moving.md#extra-high-effort-on-original-error-correction-12)
- <a id="astra-at-ultra-effort-on-original-error-correction-12"></a>[Astra at Ultra effort on original error correction 12](qec-moving.md#astra-at-ultra-effort-on-original-error-correction-12)
- <a id="sol-at-ultra-effort-on-original-error-correction-12"></a>[Sol at Ultra effort on original error correction 12](qec-moving.md#sol-at-ultra-effort-on-original-error-correction-12)
- <a id="astra-at-max-effort-on-original-error-correction-12"></a>[Astra at Max effort on original error correction 12](qec-moving.md#astra-at-max-effort-on-original-error-correction-12)
- <a id="sol-at-max-effort-on-original-error-correction-12"></a>[Sol at Max effort on original error correction 12](qec-moving.md#sol-at-max-effort-on-original-error-correction-12)
- <a id="astra-at-ultra-effort-on-original-error-correction-13"></a>[Astra at Ultra effort on original error correction 13](qec-moving.md#astra-at-ultra-effort-on-original-error-correction-13)
- <a id="sol-at-ultra-effort-on-original-error-correction-13"></a>[Sol at Ultra effort on original error correction 13](qec-moving.md#sol-at-ultra-effort-on-original-error-correction-13)
- <a id="sol-at-max-effort-on-original-error-correction-13"></a>[Sol at Max effort on original error correction 13](qec-moving.md#sol-at-max-effort-on-original-error-correction-13)
- <a id="astra-at-max-effort-on-original-error-correction-13"></a>[Astra at Max effort on original error correction 13](qec-moving.md#astra-at-max-effort-on-original-error-correction-13)
- <a id="extra-high-effort-on-original-error-correction-13"></a>[Extra-high effort on original error correction 13](qec-moving.md#extra-high-effort-on-original-error-correction-13)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-15"></a>[GPT-6.3 Astra at High effort on original error correction 15](qec-moving.md#gpt-63-astra-at-high-effort-on-original-error-correction-15)
- <a id="astra-at-ultra-effort-on-original-error-correction-15"></a>[Astra at Ultra effort on original error correction 15](qec-moving.md#astra-at-ultra-effort-on-original-error-correction-15)
- <a id="sol-at-ultra-effort-on-original-error-correction-15"></a>[Sol at Ultra effort on original error correction 15](qec-moving.md#sol-at-ultra-effort-on-original-error-correction-15)
- <a id="sol-at-max-effort-on-original-error-correction-15"></a>[Sol at Max effort on original error correction 15](qec-moving.md#sol-at-max-effort-on-original-error-correction-15)
- <a id="astra-at-max-effort-on-original-error-correction-15"></a>[Astra at Max effort on original error correction 15](qec-moving.md#astra-at-max-effort-on-original-error-correction-15)
- <a id="astra-at-ultra-effort-on-original-error-correction-14"></a>[Astra at Ultra effort on original error correction 14](qec-moving.md#astra-at-ultra-effort-on-original-error-correction-14)
- <a id="sol-at-ultra-effort-on-original-error-correction-14"></a>[Sol at Ultra effort on original error correction 14](qec-moving.md#sol-at-ultra-effort-on-original-error-correction-14)
- <a id="sol-at-max-effort-on-original-error-correction-14"></a>[Sol at Max effort on original error correction 14](qec-moving.md#sol-at-max-effort-on-original-error-correction-14)
- <a id="astra-at-max-effort-on-original-error-correction-14"></a>[Astra at Max effort on original error correction 14](qec-moving.md#astra-at-max-effort-on-original-error-correction-14)
- <a id="extra-high-effort-on-original-error-correction-14"></a>[Extra-high effort on original error correction 14](qec-moving.md#extra-high-effort-on-original-error-correction-14)
- <a id="fresh-simulation-check-on-original-error-correction-14"></a>[Fresh simulation check on original error correction 14](qec-moving.md#fresh-simulation-check-on-original-error-correction-14)
- <a id="extra-high-effort-on-original-error-correction-15"></a>[Extra-high effort on original error correction 15](qec-moving.md#extra-high-effort-on-original-error-correction-15)
- <a id="paired-errors-on-the-frozen-task-15-shots"></a>[Paired errors on the frozen Task 15 shots](qec-moving.md#paired-errors-on-the-frozen-task-15-shots)
- <a id="fresh-simulation-replay-on-original-error-correction-15"></a>[Fresh simulation replay on original error correction 15](qec-moving.md#fresh-simulation-replay-on-original-error-correction-15)

</details>

**[Reduced observations and complete model panels](qec-observations.md)**

<details>
<summary>Individual checks</summary>

- <a id="reduced-observation-qec-calibration-v1"></a>[Reduced-observation QEC calibration v1](qec-observations.md#reduced-observation-qec-calibration-v1)
- <a id="extra-high-effort-on-the-reduced-observation-case"></a>[Extra-high effort on the reduced-observation case](qec-observations.md#extra-high-effort-on-the-reduced-observation-case)
- <a id="max-effort-on-the-reduced-observation-case"></a>[Max effort on the reduced-observation case](qec-observations.md#max-effort-on-the-reduced-observation-case)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-13"></a>[GPT-6.3 Astra at High effort on original error correction 13](qec-observations.md#gpt-63-astra-at-high-effort-on-original-error-correction-13)
- <a id="gpt-63-astra-at-high-effort-on-original-error-correction-14"></a>[GPT-6.3 Astra at High effort on original error correction 14](qec-observations.md#gpt-63-astra-at-high-effort-on-original-error-correction-14)
- <a id="seven-complete-high-effort-qec-panels"></a>[Seven complete High-effort QEC panels](qec-observations.md#seven-complete-high-effort-qec-panels)

</details>

## Where did the tied decoders differ on Task 10?

GPT-6.3 Astra passed the same five checks at Medium and High on the original Task 10 simulation. Each decoder made 1,425 logical errors on 300,000 shots. The rubric measures the reduction from ordinary matching, so both earned (2,724 − 1,425) / 2,724 = 47.69%. Against the stronger offline adaptive reference, each saved 49 errors, or 3.32% of its 1,474 errors.

Each row compares the Medium decoder with one alternative on the same shots. A fix means only the alternative was wrong. An introduced error means only Medium was wrong.

| Alternative | Its errors | Fixed by Medium | Introduced by Medium | Both wrong | Both right |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ordinary matching | 2,724 | 1,769 | 470 | 955 | 296,806 |
| Correlated matching | 2,217 | 1,055 | 263 | 1,162 | 297,520 |
| Offline adaptive matching | 1,474 | 140 | 91 | 1,334 | 298,435 |
| GPT-6.3 Astra High | 1,425 | 1 | 1 | 1,424 | 298,574 |

High fixed 141 adaptive errors and introduced 92. Medium retained 140 of those fixes. It missed the other one and avoided one of the 92 new errors. The tie therefore hides two changed predictions. One submission at each effort on one simulation cannot tell us how often this tradeoff will recur.
