# Error-correction baseline and difficulty check

The existing 15-task executable decoder suite had at least one submission improve over nominal on every task. Across 165 rollouts, 124 improved, 13 tied, 18 worsened, and 10 lacked a measurable decoder result. The separately archived four-case Kaggle v2 pilot had zero repair-eligible cases. The results below are from a new structured development version with genuine repair opportunities. [Earlier pilot and correction](../paper/2026-12-08-correction/)

We tested matching inputs with GPT-6.2 Astra and GPT-6.2 Sol at high reasoning effort through the Codex subscription runner. Each model saw two unchanged controls, two diagnosis-only cases, and six repair cases. The measurement samples exposed to the agent, the samples used to qualify each repair opportunity, and the samples used to score it were independently drawn. Each final logical-error comparison paired the baseline and the proposed decoder on the same 300,000 simulated shots.

| Model | Development cases at full credit | Repair cases with fewer logical errors |
| --- | ---: | ---: |
| GPT-6.2 Astra, high | 10/10 | 6/6 |
| GPT-6.2 Sol, high | 10/10 | 6/6 |

In each repair case, the submitted adjustment reduced logical errors by 65 to 234 shots versus the unchanged decoder. These are difficulty calibration results outside the leaderboard. The perfect scores motivated a harder development version with simultaneous drift, fewer visible shots and a decoder that can already fit one change as the comparison.

## Harder six-case development check

The second development version showed only 2,400 shots per input window and used a baseline fitted to the deployment observations with one local adjustment. Agent submissions could specify two adjustments. Two unchanged controls, two diagnosis-only cases and two repair cases were matched across models. On this six-case check, Astra scored **72.04%** and Sol **72.08%**, both at high reasoning effort.

Both models improved one repair case and worsened the other. On 300,000 fresh simulated shots per case, Astra's two repairs changed the logical-error count by −447 and +56 versus the fitted baseline. Sol's changed it by −449 and +67. Both called one unchanged control a change. These six development cases give preliminary difficulty evidence. They are outside the final held-out study and leaderboard.

## Frozen 12-case follow-up

We generated 12 fresh simulated inputs under the same version before running either model. Each panel included four unchanged controls, four diagnosis-only cases and four repair cases. The two models shared the same scoring rules and independently sampled test shots for each case.

| Model | Six-case development mean | Frozen 12-case mean | Repair cases with fewer logical errors |
| --- | ---: | ---: | ---: |
| GPT-6.2 Astra, high | 72.04% | 99.72% | 4/4 |
| GPT-6.2 Sol, high | 72.08% | 89.73% | 4/4 |

Both models improved every repair case relative to the one-change fit. Astra lost some recovery credit on one repair. Sol lost recovery credit on two repairs and falsely called one unchanged control a change. The harder version still exceeded the below-80% target on fresh cases. Keep these follow-up scores separate from the released leaderboard and from the earlier development means.

## Medium-effort executable decoder audit

GPT-6.2 Astra and Sol ran 28 attempts across 14 original simulated decoder cases at medium reasoning effort. We independently replayed 27 grades. Compared with the nominal correlated decoder on the same held-out shots, 24 grades had fewer logical errors, two had the same count, and one had more. The stronger offline adaptive decoder was available for 18 grades. Eight had fewer logical errors and ten had more than that comparator.

Both nominal ties came from stationary controls. Each reproduced all 300,000 nominal predictions in its case. One other attempt recorded an execution timeout after the model turn completed. Regrading the retained submission offline reproduced the stationary control result with 749 logical errors on 300,000 shots. We retain the original execution failure and report this offline replay separately. The original archive omitted source hashes for the recovered files.

A diagnostic replay found that three submitted decoders fell back to nominal matching when their native implementations were unavailable in the scoring sandbox. The revised task prompt explicitly says that the grader cannot compile or launch external programs. On one separate matched moving-fault case with that prompt, Astra made **1,673** logical errors and Sol made **1,462** on the same 300,000 simulated shots. The nominal correlated decoder made 2,724 and the offline adaptive comparator made 2,092. These are two runtime-revision results on one case. The frozen study and its scores retain their original versions.

## Simulator data provenance

The frozen original and restricted-runtime QEC prompts describe a hardware experiment. The calibration, deployment, and grading records used in these evaluations came from a simulator. Model replies that call the validation shots hardware use the prompt's scenario terminology. The separate [Garnet replay](garnet-replay.md) documents measurements from a physical device.

## Archived medium-effort QEC task scores

We reconciled 30 archived settings across 15 error-correction tasks at medium effort. The 29 verified grades include 27 on the original prompts and two on the accepted restricted-runtime prompt for task 08. The archived timeout remains unscored here. The separately documented offline recovery had incomplete source-file provenance.

The score is the share of frozen nominal matching errors avoided on 300,000 held-out simulated shots, floored at zero. The comparisons against correlated and adaptive decoders above use their own baselines. On the 14 tasks with grades for both models, GPT-6.2 Astra averaged 50.94% and Sol averaged 53.87%.

| Task | Prompt version | GPT-6.2 Astra | GPT-6.2 Sol |
| --- | --- | ---: | ---: |
| Error correction 01 | Original | 25.40% | Unscored |
| Error correction 02 | Original | 73.26% | 76.74% |
| Error correction 03 | Original | 68.64% | 85.21% |
| Error correction 04 | Original | 28.91% | 28.91% |
| Error correction 05 | Original | 54.69% | 54.69% |
| Error correction 06 | Original | 46.63% | 46.72% |
| Error correction 07 | Original | 54.57% | 46.69% |
| Error correction 08 | Restricted runtime | 53.41% | 59.29% |
| Error correction 09 | Original | 34.28% | 40.07% |
| Error correction 10 | Original | 47.50% | 57.93% |
| Error correction 11 | Original | 58.12% | 58.12% |
| Error correction 12 | Original | 43.48% | 63.90% |
| Error correction 13 | Original | 25.51% | 25.41% |
| Error correction 14 | Original | 64.20% | 64.32% |
| Error correction 15 | Original | 59.97% | 46.19% |

## Archived high-effort executable decoder audit

We matched the original execution archive to the frozen test and reference files. The primary archive covers 15 original tasks and ten high-effort models. It has 138 numeric decoder grades from 150 planned settings. Six settings remain pending in that archive and six recorded scorer errors. The earlier suite summary also includes separate runs outside this primary archive.

All six pending entries in the original archive belong to the decoder task that later adopted an accepted runtime revision. All eight models in the original High-effort panel have scores for that revision. Across the 15 task versions, that panel has 115 grades from 120 settings. Four archived submissions lacked the required artifacts and one called an unavailable PyMatching method.

| Frozen comparison decoder | Grades with that comparison | Fewer logical errors | Same count | More logical errors |
| --- | ---: | ---: | ---: | ---: |
| Nominal matching | 138 | 116 | 9 | 13 |
| Nominal correlated matching | 138 | 67 | 20 | 51 |
| Pairwise-correlation decoder | 138 | 60 | 2 | 76 |
| Offline adaptive correlated decoder | 88 | 23 | 0 | 65 |

Each comparison uses the same 300,000 held-out simulated shots for the submission and its reference. The adaptive comparator is available for a subset of the original tasks.

All 20 High-effort submissions with the same error count as nominal correlated matching reproduced its prediction on every one of their 300,000 grading shots. Sixteen submissions were on three stationary controls. The four others were on four simulated drift tasks. The scoring shots are shared by submissions within a task. The benchmark grade still uses ordinary nominal matching. Three of the four drift submissions with tied predictions diagnosed the fault correctly. Three submissions used nominal correlated matching directly, and one fell back to it when the optional native code was unavailable in the grader. All four missed both repair checks.

Three original tasks had equal error counts for the nominal correlated decoder and the true-noise correlated reference. These were three intended controls where the frozen task labels the nominal noise model adequate. We independently replayed both decoders and found identical predictions on all 900,000 held-out shots across these controls. Every original task had at least one measured high-effort result with a different error count from the nominal correlated decoder. These counts measure performance relative to each comparison decoder. They leave all frozen grades and pass criteria in place.

### Retrospective comparison with the best available reference

For each task, we took the lowest observed error count among nominal correlated matching, the pairwise-correlation decoder, the stale decoder, and the offline adaptive decoder when available. Within each task, the submissions and reference decoders used the same held-out shots. Across 138 archived high-effort grades, 42 had fewer logical errors, one tied, and 95 had more. At least one submission improved on this comparison on 14 of 15 tasks. These values describe the frozen samples and select the comparison retrospectively.

On four of the ten tasks with an adaptive decoder, its error count fell within ten of true-regime correlated matching on the same 300,000 shots per task. The true-regime decoder has privileged information and represents one reference method. The observed count differences can guide fresh qualification of a revised task.

In the completed prediction replay of these ten comparisons, true-regime matching made fewer errors on eight tasks and more on two. The largest observed gaps were 2,636 fewer errors on task 07 and 855 fewer on task 09. Both are retrospective observations on one frozen sample per task and motivated the fresh comparison below.

### Matched baseline audit across reasoning efforts

We applied the same comparison to the archived Extra-high and the verified Max grades through both Task 14 results on the original task versions. Each task uses 300,000 frozen simulated grading shots. Attempts without a numeric grade are outside these counts.

| Reasoning effort | Grades | Fewer logical errors | Same count | More logical errors |
| --- | ---: | ---: | ---: | ---: |
| High | 138 | 42 | 1 | 95 |
| Extra-high | 27 | 17 | 0 | 10 |
| Max | 25 | 11 | 0 | 14 |
| Total | 190 | 70 | 1 | 119 |

Across the three efforts, all 15 original tasks had at least one submitted decoder that beat the strongest available archived non-oracle reference. The 25 verified Max grades cover thirteen tasks, with a win on seven. These are descriptive comparisons on the original shots. The benchmark grade and its required checks are scored separately, and the fresh-draw results below have their own denominators.

### Baseline comparison on the current QEC versions

The [December 12 score matrix](../data/audits/codex-52-task-effort-scores.csv) contains 296 verified QEC grades across 15 task versions. For each grade, we compared the submitted decoder with three references on the same 300,000 frozen simulated shots. Each row below describes the same 296 submissions.

| Comparison decoder | Submission made fewer errors | Same error count | Submission made more errors |
| --- | ---: | ---: | ---: |
| Ordinary nominal matching (the grading reference) | 276 | 9 | 11 |
| Nominal correlated matching | 198 | 40 | 58 |
| Strongest archived non-oracle reference for the task | 135 | 1 | 160 |

We compared the predictions behind every equal error count. The nine submissions tied with ordinary matching and the 40 tied with nominal correlated matching reproduced their respective reference predictions on every shot. Of the 40 correlated ties, 38 came from the three stationary controls (16 on Task 01, ten on Task 02 and twelve on Task 03). These checks use retained submissions. For the earlier GPT-6.2 Astra submission on Task 03 at Medium effort, the archived write history corroborates the retained decoder, but the original source digest is unavailable.

The strongest archived reference had one tie. That submission changed 18 predictions, as detailed below. The tables by effort and task use the strongest archived reference.

| Prompt version and effort | Grades | Fewer logical errors | Same count | More logical errors |
| --- | ---: | ---: | ---: | ---: |
| Original, Low | 41 | 21 | 0 | 20 |
| Original, Medium | 32 | 17 | 0 | 15 |
| Original, High | 121 | 42 | 1 | 78 |
| Original, Extra-high | 27 | 17 | 0 | 10 |
| Original, Max | 27 | 11 | 0 | 16 |
| Original, Ultra | 28 | 12 | 0 | 16 |
| Task 08 restricted runtime, Low | 3 | 3 | 0 | 0 |
| Task 08 restricted runtime, Medium | 2 | 2 | 0 | 0 |
| Task 08 restricted runtime, High | 9 | 5 | 0 | 4 |
| Task 08 restricted runtime, Extra-high | 2 | 2 | 0 | 0 |
| Task 08 restricted runtime, Max | 2 | 2 | 0 | 0 |
| Task 08 restricted runtime, Ultra | 2 | 1 | 0 | 1 |
| Total | 296 | 135 | 1 | 160 |

All 14 original-prompt tasks and the accepted restricted-runtime task 08 had at least one submission with fewer errors than its comparison decoder. Of the 135 observed wins, 122 prevented at least ten net errors. GPT-6.2 Astra and GPT-6.2 Sol accounted for 93 wins across their 177 verified grades. Other models showed improvement on task 01, where those two models made more errors than the comparison decoder in all eleven of their verified settings.

Of 780 model and effort settings, 296 had grades, 474 had no grade and ten recorded an unscored attempt. An earlier 277-grade [joint check of reports, repairs and tool records](qec-tool-budget.md#can-one-submission-both-diagnose-and-improve) found qualifying submissions on all 15 tasks. The strongest available decoder was selected retrospectively on the same frozen sample, and different model settings on a task share those shots. These comparisons measure observed headroom under the frozen conditions. The benchmark grade uses the task rubric and the ordinary nominal matching baseline.

The sole equal-count comparison was GPT-6 Astra at High effort on original task 03. Both the submitted decoder and the fitted pairwise-correlated reference made **52 logical errors on the same 300,000 simulated shots**. The archived submission's weighted matching ensemble changed 18 predictions, fixing nine errors and introducing nine. It made 117 fewer errors than ordinary nominal matching and one fewer than nominal correlated matching. The paired replay uses the original grade and adds the count of differing predictions.

#### Headroom by current QEC task

Each row uses a consistent reference across the task's model settings. The reference is the lowest archived error count among nominal correlated matching, fitted pairwise matching, stale correlated matching, and adaptive correlated matching, where available. GPT-6.2 Astra and Sol's signed High-effort counts show the reference errors minus the submission errors. Positive values mean the submission made fewer errors on the same 300,000 simulated shots.

| Task | Graded | Fewer errors | Same count | More errors | Largest reduction | Astra High | Sol High |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 | 20 | 2 | 0 | 18 | 164 | -15 | -15 |
| 02 | 21 | 8 | 0 | 13 | 25 | -1 | +12 |
| 03 | 21 | 5 | 1 | 15 | 27 | -1 | -1 |
| 04 | 21 | 19 | 0 | 2 | 705 | +169 | +169 |
| 05 | 21 | 18 | 0 | 3 | 453 | +210 | +210 |
| 06 | 20 | 17 | 0 | 3 | 300 | +47 | +46 |
| 07 | 17 | 16 | 0 | 1 | 3,051 | +2,625 | +1,595 |
| 08 (restricted runtime) | 20 | 15 | 0 | 5 | 847 | +839 | +788 |
| 09 | 19 | 4 | 0 | 15 | 211 | -356 | -402 |
| 10 | 19 | 10 | 0 | 9 | 328 | +54 | -751 |
| 11 | 20 | 2 | 0 | 18 | 113 | -230 | +113 |
| 12 | 19 | 8 | 0 | 11 | 138 | +8 | -197 |
| 13 | 20 | 4 | 0 | 16 | 205 | -192 | -189 |
| 14 | 19 | 3 | 0 | 16 | 84 | -203 | -6 |
| 15 | 19 | 4 | 0 | 15 | 46 | -104 | -74 |

For the restricted-runtime Task 08, adaptive correlated matching made 2,092 errors. Earlier Max and Ultra margin comparisons used the 1,834-error windowed method, which was given the simulator's candidate noise circuits and inferred the active regime. The table uses the adaptive reference for all Task 08 settings. On that reference, Astra Max prevented 846 net errors, Sol Max prevented 363, Astra Ultra prevented 840, and Sol Ultra made 190 more errors. The windowed results remain available as a separate comparison with extra information.

### How many improvements are distinguishable?

At the [284-grade snapshot](https://github.com/itsloganmann/quantum-agent-bench-public/blob/7cd896ab21a1211fffdf08f3027a9ef021c1e4c3/data/audits/codex-52-task-effort-scores.csv), **130 submissions beat the strongest archived reference, with at least 85 distinct prediction patterns across tasks**. We counted different logical-error totals within each task, then summed those counts. Two different totals on the same shots require different predictions. Identical totals can conceal different errors, so this gives a lower bound. It does not count independent trials or distinct algorithms.

| Criterion on the same submission | Settings | Distinct winning totals summed over tasks | Tasks with a win | Tasks with two models earning different winning totals |
|---|---:|---:|---:|---:|
| Fewer errors than the strongest archived non-oracle reference | 130 | 85 | 15 | 15 |
| Also passes all five checks, reports the exact condition and has a complete tool record within budget | 97 | 62 | 15 | 14 |
| Same checks and at least ten net errors prevented | 87 | 56 | 15 | 11 |

We applied the [joint check](qec-tool-budget.md#can-one-submission-both-diagnose-and-improve) to the earlier 277 grades and seven additional Low-effort grades. On Task 04, 14 of the 17 qualifying settings prevented exactly 169 errors. The other three prevented 242, 386 and 705. On Task 13 only one submission met the joint criteria. With the descriptive ten-error cutoff, Tasks 12 through 15 each have qualifying results from just one model. The cutoff does not change a grade.

To reproduce the first row, use [the task reference counts](https://github.com/itsloganmann/quantum-agent-bench-public/blob/7cd896ab21a1211fffdf08f3027a9ef021c1e4c3/data/audits/qec-headroom-by-condition-c5b0cf3.csv). For each positive QEC score, round ordinary errors × (1 − score) to the nearest integer. Retain counts below the task's strongest reference. A clipped zero cannot beat that reference. The stricter rows also require archived reports and execution records.

### Choosing a model without using the target score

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

### What changes with a stronger baseline?

Six models had High-effort grades on all 15 current QEC tasks in the [matrix at a7abaf6](https://github.com/itsloganmann/quantum-agent-bench-public/blob/a7abaf68d4c5ab200ccd64de38fa2e56b3efdb95/data/audits/codex-52-task-effort-scores.csv). We kept those models fixed to compare the three references. They were GPT-6 Astra, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra and GPT-6.2 Sol. Task 08 uses the restricted-runtime prompt.

| Simulated condition | Submissions | Beat ordinary matching | Beat correlated matching | Beat the strongest archived non-oracle decoder |
| --- | ---: | ---: | ---: | ---: |
| Stationary controls (01–03) | 18 | 16 | 5 | 4 |
| Changed conditions (04–15) | 72 | 72 | 55 | 35 |

A submission can win in several columns. Each win means strictly fewer logical errors on the same 300,000 shots as the reference. On changed conditions, ordinary matching gave every submission a win. The stronger comparison split those 72 submissions into 35 wins and 37 losses. The strongest reference was chosen retrospectively for each task. The six submissions on a task share its simulated shots.

To reproduce the table, filter the linked matrix to the six models at High effort and the error-correction environment. Use the [reference error counts](../data/audits/qec-headroom-by-condition-c5b0cf3.csv) for each task. Count a win if the score exceeds one minus the reference errors divided by ordinary matching errors, allowing half a unit in the ninth decimal place for rounding. A zero score alone cannot distinguish a tie with ordinary matching from a loss.

### When a correct diagnosis falls short of repair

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

### Same decoder predictions, different report checks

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

### When equal scores hide different predictions

In that snapshot, GPT-6.2 Astra and GPT-6.3 Astra had seven shared High-effort QEC grades. They had equal error counts on Tasks 01–06 and different counts on Task 15. We checked the six ties using the archived submissions, identical prompts and inputs within each task, and the frozen grading sandbox.

* On Tasks 01–03, both models reproduced nominal correlated matching on every shot.
* On Tasks 04 and 05, the two submissions again agreed on every shot. Both beat nominal correlated matching on each task.
* On Task 06, each submission made 1,670 errors. They agreed on 299,998 of 300,000 shots. Each was right once when the other was wrong. Reversing the order in which we ran the decoders reproduced both prediction sequences. We kept the shots in their original order.

The two models submitted different decoder source files for all six tasks. These comparisons cover the frozen shots only.

### How often a repair beats stronger baselines

On the 12 tasks with a changed noise model, **197 of 210** graded submissions beat ordinary matching. Of those 197, **160** also beat correlated matching and **104** beat the strongest archived non-oracle reference. Only two reproduced correlated matching shot for shot. The other 32 exact matches came from the three stationary controls, where the installed noise model was already adequate.

| Simulator condition | Graded | Beat none | Beat only ordinary | Beat ordinary and correlated only | Beat all three |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stationary controls (01–03) | 56 | 7 | 33 | 1 | 15 |
| Changed conditions (04–15) | 210 | 13 | 37 | 56 | 104 |
| All tasks | 266 | 20 | 70 | 57 | 119 |

Each submission appears in one category. A win requires strictly fewer logical errors on the same 300,000 simulated shots. A decoder can beat ordinary matching by using correlations alone. These comparisons do not isolate the effect of adapting to a change. The strongest reference was selected retrospectively, and multiple submissions share the same shots.

This snapshot uses the [December 11 matrix at c5b0cf3](https://github.com/itsloganmann/quantum-agent-bench-public/blob/c5b0cf3698ccca606df74ed7547ecfc4fdd19d00/data/audits/codex-52-task-effort-scores.csv) and the [per-task baseline counts](../data/audits/qec-headroom-by-condition-c5b0cf3.csv). To reproduce the win categories, compare each verified score with 1 minus the reference error count divided by the ordinary error count, allowing for nine-decimal rounding. Identical predictions require the separate shot-level check described above. The original grades are unchanged.

### Fresh simulation check on original tasks 07 and 09

We selected two unchanged decoders from the archived high-effort runs and first reproduced their frozen grades. We then evaluated them on two fresh 60,000-shot simulated draws per task using the original circuit conditions. Every comparison within a draw uses the same detector samples and logical outcomes. The known-model window receives the true circuit models and infers the state from the detector sequence. The labeled-state reference additionally receives the true noise state of every shot.

| Task and draw | Adaptive reference errors | Known-model window errors | Labeled-state reference errors | Archived agent errors | Agent errors prevented vs. adaptive |
| --- | ---: | ---: | ---: | ---: | ---: |
| Error correction 07, draw 1 | 1,852 | 1,843 | 1,312 | 1,316 | 536 |
| Error correction 07, draw 2 | 1,684 | 1,713 | 1,228 | 1,228 | 456 |
| Error correction 09, draw 1 | 674 | 610 | 479 | 621 | 53 |
| Error correction 09, draw 2 | 702 | 642 | 552 | 644 | 58 |

The archived GPT-6.2 Astra submission on task 07 and GPT-6.1 Sol submission on task 09 improved on the adaptive reference in both draws. The known-model window recovered less than half the labeled-state gain on each draw. These selected decoder replays show that both original simulated tasks can measure repair on fresh samples. They are outside the leaderboard and the frozen grades retain their original denominators.

### Fresh simulation transfer on original tasks 11 and 13

We fixed two archived high-effort submissions before drawing any new samples. These were selected from previously observed favorable comparisons. The original task 11 GPT-6.2 Sol submission reproduced 253 errors against 366 for adaptive matching. The original task 13 GPT-6.1 Sol submission reproduced 1,199 errors against 1,313. We evaluated the unchanged decoders on two fresh simulated draws per task, with 120,000 shots per draw. Within each draw both decoders saw the same detector records and were evaluated against the same logical labels.

| Task and draw | Adaptive errors | Archived decoder errors | Fixed errors | Introduced errors | Net errors prevented |
| --- | ---: | ---: | ---: | ---: | ---: |
| Error correction 11, draw 1 | 133 | 101 | 55 | 23 | 32 |
| Error correction 11, draw 2 | 159 | 114 | 69 | 24 | 45 |
| Error correction 13, draw 1 | 524 | 504 | 124 | 104 | 20 |
| Error correction 13, draw 2 | 509 | 493 | 122 | 106 | 16 |

Both selected submissions made fewer logical errors than adaptive matching on both preselected draws. These paired counts describe transfer to fresh samples from the original simulator processes, with 480,000 shots across the four comparisons. The frozen leaderboard grades retain their original samples and denominators.

## Which repairs changed between Low and High effort?

GPT-6.3 Astra passed **9 of 11** changed-condition tasks at each effort. Both reports identified the simulated condition exactly on all 11. The same number of passes hid two different outcomes.

| Repair result | Tasks | Count |
| --- | --- | ---: |
| Both passed | 04, 05, 06, 07, 08, 11, 12, 14 | 8 |
| Only Low passed | 13 | 1 |
| Only High passed | 15 | 1 |
| Neither passed | 09 | 1 |

Each pair used the same task version and 300,000 simulated grading shots. Task 08 kept its restricted runtime. Task 10 Low was unscored, so the comparison covers 11 of 12 changed conditions. Both efforts passed all three stationary controls separately. Low made fewer logical errors on two changed tasks, tied on three and made more on six. These are single attempts on shared cases.

### Task 15 on the same shots

Both submissions identified the moving gate fault and all 20 affected sites. High made 308 logical errors and passed both repair checks. Low made 414 and exceeded both limits (353 for absolute repair and 332 for relative repair). The scores of 59.58% and 45.67% measure the reduction from ordinary matching.

The last two columns show how Low changed errors relative to each row in an isolated replay.

| Comparison | Errors | Fixed by Low | Introduced by Low |
| --- | ---: | ---: | ---: |
| Ordinary matching | 762 | 510 | 162 |
| Nominal correlated matching | 401 | 18 | 31 |
| Adaptive correlated matching | 309 | 48 | 153 |
| GPT-6.3 Astra High | 308 | 48 | 154 |

High corrected 28 errors from adaptive matching and introduced 27. Its one-error advantage is specific to this simulated batch.

An equal score can also hide different mistakes. [GPT-6.2 Sol Max](#sol-at-max-effort-on-original-error-correction-15) also made 414 errors. Against the same nominal correlated predictions, Sol fixed 17 errors and introduced 30. Low fixed 18 and introduced 31.

Both Astra submissions contained an optional compiled refinement. It was unavailable in the replay sandbox. For each effort, forcing portable matching reproduced every prediction from the unmodified replay. The original High receipt recorded an error count without a prediction digest, so the paired counts describe the reconstructed outputs. The replay adds no model grades or hardware evidence.

## How much did shot order matter on Task 14?

On the same 300,000 simulated shots, GPT-6.3 Astra at Low and High effort correctly reported the moving gate fault and all affected sites. Both repairs passed. High made 302 logical errors. Low agreed on all but one prediction and made 303 errors. Their scores of 64.55% and 64.44% measure the reduction from 852 errors with ordinary matching.

The choice of reference changes the conclusion. Low made 155 fewer errors than nominal correlated matching (458). Against adaptive matching (298), Low corrected 21 errors but introduced 26. The five extra errors describe this batch only.

We replayed the Low decoder with the same matching step and changed how it used surrounding observations to locate the fault. The last two columns compare the submitted decoder with each alternative.

| Observations used to infer the fault | Logical errors | Fixed by submission | Introduced by submission |
| --- | ---: | ---: | ---: |
| Current shot alone | 581 | 363 | 85 |
| Earlier and current shots | 309 | 9 | 3 |
| Full sequence (submitted) | 303 | 0 | 0 |

Most of the reduction from 581 to 303 errors was already present when the decoder used only earlier and current shots. The optional compiled path was unavailable during grading. Forcing the portable fallback reproduced all 300,000 predictions. These offline controls add no grades and measure no hardware latency.

## What changed the repair on Task 13?

GPT-6.3 Astra correctly reported the moving fault, its mechanism and all affected sites at both Low and High effort. On the same 300,000 frozen simulated shots, Low passed both repair checks with **1,176 errors**. High missed both with **1,568**. The two submissions disagreed on 774 shots. Low fixed 583 errors and introduced 191 relative to High. This is one comparison between two submitted programs. It cannot establish a general effect of reasoning effort.

The grade measures the reduction in errors relative to ordinary matching (1,972 errors). Low scored 40.37% and High scored 20.49%. Against adaptive matching (1,313 errors), Low corrected 321 mistakes and introduced 184. Where all three references agreed, Low prevented eight net errors on 298,013 shots. On the other 1,987 shots it prevented 129. The third reference was nominal correlated matching (1,502 errors).

We varied two decisions in the Low program while keeping the matching method and shots fixed. The location list could stay as inferred from the visible deployment data or be revised from the unlabeled grading batch. The state estimate could use observations through the current shot or include later shots as well.

| Candidate fault locations | Forward state estimate | State estimate using both directions |
| --- | ---: | ---: |
| Fixed from deployment | 1,543 | 1,499 |
| Updated from the grading batch | 1,214 | 1,176 (submitted) |

Updating the list reduced errors by 329 with forward estimates and 323 with both directions. Including later shots reduced errors by 44 with a fixed list and 38 with an updated list. Only the second row met the 1,328-error recovery limit. Even its forward column uses the batch to select locations, so it does not establish live decoding performance.

The optional compiled search was unavailable in grading. Forcing the matching fallback reproduced every submitted prediction. These retrospective controls add no grades. The agent's separate development simulation is excluded.

## How similar were the Task 11 decoders?

On the original prompt, GPT-6.3 Astra Low identified the moving fault and passed all five checks. Its decoder made **370 logical errors on 300,000 frozen simulated shots**. The 58.00% grade measures the reduction of 511 errors relative to ordinary matching. Adaptive matching made four fewer errors than Low.

| Comparison on the same shots | Errors | Errors Low corrected | Errors Low introduced | Net errors prevented by Low |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 881 | 659 | 148 | 511 |
| Nominal correlated matching | 509 | 204 | 65 | 139 |
| Adaptive correlated matching | 366 | 23 | 27 | −4 |
| GPT-6.3 Astra High | 369 | 0 | 1 | −1 |
| Low with forward state selection only | 372 | 7 | 5 | 2 |

Seven different decoder programs made 369 errors each. They were GPT-6.2 Astra at Medium, Extra-high, Max and Ultra, GPT-6.2 Sol at Medium and Max, and GPT-6.3 Astra at High. All 21 pairs agreed on every prediction. Compared with adaptive matching, each corrected 24 errors and introduced 27. Low agreed with this group on 299,999 shots and missed the remaining one. Across the 20 graded submissions, two beat adaptive matching. Agreement on these shots does not establish that the programs behave identically on new data.

The Low submission used a sequence of detector observations to infer the fault location before applying correlated matching. It selected cases for further search, but the optional compiled routine was unavailable in the grader. Forcing the matching fallback reproduced all 300,000 submitted predictions. Choosing the best state at each step without tracing back through later observations gave 372 errors. These retrospective controls add no grades. The separate simulation used by the agent during development did not supply the graded predictions.

## Did tied decoders make the same mistakes on Task 10?

We compared all five pairs with equal logical error counts among the 19 graded submissions on the original prompt. Seven submissions contributed to these ties. We checked their binary predictions on the same 300,000 frozen simulated shots.

| Submissions | Errors each | Shots with different predictions per pair | Errors shared per pair |
|---|---:|---:|---:|
| GPT-6.2 Astra Low and Max | 1,424 | 2 | 1,423 |
| GPT-6.2 Astra Extra-high and Ultra, GPT-6.3 Astra High | 1,425 | 0 in all three pairs | 1,425 |
| GPT-6.2 Astra Medium and GPT-6.2 Sol Low | 1,430 | 40 | 1,410 |

In the last row, each submission was right on 20 of the 40 disagreements. In the middle row, all three fixed the same 141 errors from adaptive correlated matching and introduced the same 92. Matching on this sample does not establish that the implementations are equivalent on new data.

**Separate unscored attempt.** GPT-6.3 Astra Low reported the moving fault correctly. Its decoder tried to launch a C++ compiler during grading. The sandbox denied the request, and the decoder had no fallback. The original instructions omitted this restriction. Replaying the unmodified submission reproduced the failure before any logical predictions were returned. The matrix leaves this score blank and excludes the attempt from the 19 grades. The agent's separate development simulation cannot supply a held-out score.

## Where did Task 09 lose ground?

GPT-6.3 Astra Low correctly reported the change on the original prompt and missed both repair thresholds. The submitted decoder made **3,769 logical errors** in 300,000 frozen simulated shots. Its 34.28% grade measures the reduction from ordinary matching. A stronger reference changes the comparison.

| Reference | Reference errors | Errors Low fixed | Errors Low introduced | Net errors prevented |
|---|---:|---:|---:|---:|
| Ordinary matching | 5,735 | 3,575 | 1,609 | +1,966 |
| Nominal correlated matching | 4,610 | 2,167 | 1,326 | +841 |
| Adaptive correlated matching | 3,394 | 1,185 | 1,560 | −375 |

**Most of the deficit came on shots where all three references agreed.** On those 293,859 shots, the references shared 1,837 errors. Low fixed 419 but introduced 731, for 312 additional errors. On the remaining 6,141 shots it fixed 766 adaptive errors and introduced 829, for 63 additional errors. High also lost ground in both groups, by 301 and 63 respectively. These are descriptive counts on shared shots. Agreement alone cannot tell a decoder which predictions to change.

**Equal totals can hide different mistakes.** In an isolated replay the Low submission used its fallback path. Forcing that path reproduced every prediction. Omitting the backward step in its state estimate raised its error count to 3,778. The analogous forward-only control for High made exactly as many errors as the intact Low submission, 3,769, but the two disagreed on 536 shots. Each was correct on 268 of those. The controls still use information from the full batch. Neither is an online test or an additional grade.

## What improved on Task 08?

A decoder can improve by solving the original problem more accurately, by adapting to the changed noise, or both. We separated these effects in the GPT-6.3 Astra Low and High submissions on the restricted-runtime prompt. Both diagnosed the change correctly and passed all five checks. **A lower error count alone would not tell us whether they tracked the change.**

We replayed each program on the same 300,000 simulated shots. In isolated copies we forced the original noise model, retained only a fixed background correction, or let the decoder track changes. We also stopped each variant after correlated matching or let it refine uncertain predictions using likelihoods. The table shows logical errors. Only the two entries in bold are graded submissions.

| Noise model | Low, matching | Low, with refinement | High, matching | High, with refinement |
|---|---:|---:|---:|---:|
| Original | 2,724 | 1,938 | 2,724 | 1,896 |
| Fixed background correction | 2,486 | 1,709 | 2,486 | 1,687 |
| Changes tracked | 1,805 | **1,269** | 1,804 | **1,245** |

Even with the original noise model, refinement beat the adaptive reference (2,092 errors) by 154 errors at Low and 196 at High. Given a correct diagnosis, both counts would satisfy the two numerical repair limits of 2,261 and 2,250 errors. These controls use the submitted algorithms, which were developed after seeing the deployment observations. They isolate use of a changing noise model during decoding. They do not test what an agent could design without those observations.

**How much did tracking add?** Keeping refinement on, tracking instead of using the fixed background corrected 644 errors and introduced 204 at Low, preventing 440 net errors. At High it corrected 619 and introduced 177, preventing 442. The effects depend on the order of comparison. For High, refinement prevented 828 errors with the original model but 559 with tracking. Adding the largest improvements from each switch would overstate the benefit.

### Paired results on the frozen test

| Reference | Reference errors | Errors Low fixed | Errors Low introduced | Net prevented |
|---|---:|---:|---:|---:|
| Ordinary matching | 3,591 | 2,718 | 396 | 2,322 |
| Nominal correlated matching | 2,724 | 1,802 | 347 | 1,455 |
| Adaptive correlated matching | 2,092 | 1,118 | 295 | 823 |
| GPT-6.3 Astra High | 1,245 | 77 | 101 | −24 |

Low scored **64.66%** and High **65.33%**, both relative to ordinary matching. Before refinement the tracked decoders disagreed on three shots. The final submissions disagreed on 178. Of the adaptive reference's 2,092 errors, both submissions corrected 1,086, Low alone corrected 32 and High alone corrected 57. Both missed 917. The full batch was available to each decoder. These are retrospective controls on one draw and carry no new grades or hardware claims.

Low's development simulation also produced 1,269 errors. We reconstructed its labeled rows from the logged simulation settings and verified that the two datasets differ even after removing row order. Ordinary matching made 3,839 errors in development and 3,591 on the frozen test. Only the latter test determined the grade.

## Low and High effort on Task 07

GPT-6.3 Astra Low made 6,765 logical errors and High made 6,767 on the same 300,000 simulated shots. Both passed all five checks. The two decoders agreed on 299,994 shots, so the two-error gap gives little reason to prefer one effort level.

| Reference for Task 07 | Reference errors | Errors Low fixed | Errors Low introduced | Net prevented |
|---|---:|---:|---:|---:|
| Ordinary matching | 16,187 | 12,071 | 2,649 | 9,422 |
| Nominal correlated matching | 15,950 | 11,586 | 2,401 | 9,185 |
| Fitted to unlabeled observations | 9,394 | 4,088 | 1,459 | 2,629 |
| GPT-6.3 Astra High | 6,767 | 4 | 2 | 2 |

Low's **58.21%** reduction uses ordinary matching as the denominator. Among the 9,394 errors of the fitted decoder, both efforts fixed 4,088, High alone fixed two and both missed 5,304. On shots that the fitted decoder got right, High alone introduced four errors and both efforts introduced 1,459.

### What did the grader execute?

On 20,000 validation shots, Low's compiled search made 31 errors. The grader ran its matching fallback, which made 45 errors on those validation shots. We verified the path by placing a diagnostic stop in an isolated copy. The unmodified submission earned the grade.

### How much did temporal context help?

We changed only how the fallback combined evidence across shots. With neither direction of temporal inference it made 8,479 errors. With the forward pass it made 6,854. Adding the backward pass fixed 136 and introduced 47, leaving 6,765. All three variants still selected candidate sites using the whole batch. These retrospective controls measure the contribution of temporal inference on one frozen draw. They establish neither streaming performance nor hardware latency and add no grades.

## Low and High effort on Task 06

GPT-6.3 Astra Low made 1,673 logical errors and High made 1,670 on the same 300,000 simulated shots. Both passed the five checks. The two decoders disagreed on just five shots. Low fixed one error relative to High and introduced four. On Tasks 01 through 05 and 12, the Low and High submissions differed in source code but agreed on every prediction within each pair.

| Reference for Task 06 | Reference errors | Errors Low fixed | Errors Low introduced | Net prevented |
|---|---:|---:|---:|---:|
| Ordinary matching | 3,129 | 2,059 | 603 | 1,456 |
| Nominal correlated matching | 2,345 | 994 | 322 | 672 |
| Fitted to unlabeled observations | 1,717 | 155 | 111 | 44 |

Low's **46.53%** reduction uses ordinary matching as its denominator. Its compiled search made 34 errors in development on 20,000 validation shots. The grader used the matching fallback, which made 47 errors on those validation shots. An isolated copy with a diagnostic stop in that path confirmed the fallback. The unchanged submission earned the grade.

### Does the choice of neighboring shots matter?

We replayed each decoder with different amounts of context on the original shots. These retrospective checks add no grades.

| GPT-6.3 Astra | Current shot alone | Current and earlier shots | Full submitted rule | Errors fixed / introduced by full vs earlier |
|---|---:|---:|---:|---:|
| Low | 1,943 | 1,695 | 1,673 | 37 / 15 |
| High | 1,752 | 1,673 | 1,670 | 8 / 5 |

Low used a centered 21-shot window. Moving it to end at the current shot exchanged ten later shots for ten earlier ones. The 37 corrections and 15 new errors persisted after excluding the 30 boundary positions where either window was incomplete. The single-shot control rescaled the current count to the same window length. For High, the earlier-only control removed the backward pass. These changes test different ways of using context. They do not establish a latency benefit or a hardware result.

**Equal totals can hide different failures.** Low's submitted rule and High's earlier-only control each made 1,673 errors. They disagreed on 14 shots, with seven correct predictions unique to each. This is a comparison on one frozen draw.

## Low effort on Task 05

GPT-6.3 Astra correctly located a change in noise on one qubit and passed all five checks. Low, Medium and High made identical predictions on 300,000 frozen simulated grading shots. Each made 1,933 logical errors, a **54.69%** reduction against ordinary matching (4,266 errors). Nominal correlated matching made 3,780 errors. Against a decoder fitted to the unlabeled observations (2,143 errors), each fixed 634 errors and introduced 424. The net reduction of 210 errors describes one prediction pattern shared by all three effort settings.

At Low effort, the compiled search made 47 errors on 20,000 validation shots during development. The same submission used its correlated matching fallback in the grader and made 64 errors on those validation shots. An isolated diagnostic copy raised a unique error at the fallback, confirming which path ran. Only the unchanged submission received a grade.

At Medium effort, the agent reported 1,309 errors on a separate simulation it generated from its fitted model. The grader used a different sample and the submission’s fallback decoder. We confirmed the fallback with a diagnostic copy that stopped on entering that branch. A second copy using only correlated matching on the adjusted circuit reproduced all 300,000 graded predictions. Only the original submission counted toward the score.

## Can one fitted rate match the Task 04 result?

**Yes, by error count.** GPT-6.3 Astra at Medium effort correctly identified a global change in readout noise and passed all five checks. Low, Medium and High made identical predictions on the 300,000 frozen simulated shots. Each reduced 4,870 ordinary matching errors to 3,462, a **28.91%** reduction. Against the archived fitted pairwise decoder, each corrected 683 errors and introduced 514.

We checked a simpler explanation for the repeated score. We replaced the nominal circuit’s common bit-flip probability with a single value estimated from the unlabeled deployment observations. With this change alone, correlated matching also made 3,462 errors. The two methods were both right on 296,536 shots and both wrong on 3,460. On four shots they disagreed, with two errors in each direction. The score alone cannot distinguish these decisions.

Of the 21 model settings graded on Task 04, four had fewer errors than the single-rate fit, 15 tied and two had more. The bitwise comparison above covers the three GPT-6.3 Astra submissions. Equal counts on other submissions do not establish identical decisions.

### Does the same assumption work on other tasks?

We applied the same rule to every original-prompt task with this exact nominal circuit. Task 08 has a different runtime contract and is excluded. Each row uses 300,000 simulated grading shots. Fixes and introductions are relative to nominal correlated matching. The final column retains the strongest non-oracle comparator in the archived reference set.

| Task | Estimated flip rate | Single-rate errors | Nominal correlated errors | Fixed | Introduced | Archived best errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 | 0.2918% | 752 | 749 | 0 | 3 | 734 |
| 04 | 1.4959% | 3,462 | 4,536 | 1,682 | 608 | 3,631 |
| 05 | 1.2635% | 3,713 | 3,780 | 1,053 | 986 | 2,143 |
| 06 | 0.6875% | 2,348 | 2,345 | 307 | 310 | 1,717 |
| 07 | 2.0773% | 15,954 | 15,950 | 6,356 | 6,360 | 9,394 |
| 09 | 1.1532% | 4,739 | 4,610 | 1,171 | 1,300 | 3,394 |
| 10 | 0.7483% | 2,142 | 2,217 | 350 | 275 | 1,474 |
| 13 | 0.6309% | 1,513 | 1,502 | 160 | 171 | 1,313 |

The fit improved on nominal correlated matching on three tasks and lost on five. It beat the archived best on Task 04 only. On the unchanged Task 01 it added three errors without fixing any. On Task 07 the net change of four additional errors masks 12,716 disagreements. A global rate adjustment is a useful comparison for the specific shift on Task 04. These results give little support for applying it indiscriminately.

**Method.** This retrospective check was motivated by the known Task 04 tie. We fixed the rule before scoring these fits. We kept every other noise parameter unchanged and fitted one probability across all X_ERROR instructions, including reset and measurement. For each detector, multiply the sign factors (1 − 2q) of all independent errors that flip it in the undecomposed Stim model, where q is the probability of that error. Half of one minus that product is the predicted firing probability. Match the average of the 120 predictions to the observed fraction of fired detectors across 20,000 deployment shots (2,000 on Task 10). Solve on [0, 0.1] and keep the unrounded estimate. No grading labels enter the fit.

We used Stim 1.16.0 and PyMatching 2.4.0 with correlations enabled on the decomposed model. A second calculation checked the fitted rates by bisection. Decoding the same shots in seven chunks reproduced every prediction. This analysis adds no grades and leaves the scoring rule and archived references unchanged. The fitted rate alone cannot distinguish measurement faults from reset faults.

**Execution check.** During development the Medium submission logged 36 errors on 20,000 validation shots with a compiled search available. The unmodified grader replay made 49 on those same validation shots. In a temporary copy, an exception triggered only when the compiled library was unavailable. Both the validation and grading replays reached that branch. The unmodified grading replay reproduced the official result with the correlated fallback. The separate development simulation gives no grade for the compiled search on the frozen inputs.

## Low effort on Task 04

GPT-6.3 Astra correctly reported a global change in readout noise and passed all five checks. Low and High made the same 3,462 logical errors on the same 300,000 simulated grading shots. Ordinary nominal matching made 4,870 errors, so the benchmark score was **28.91%**. Nominal correlated matching made 4,536 errors. A separate decoder fitted to the unlabeled observations made 3,631. Against that fit, Low corrected 683 errors and introduced 514. The two effort settings provide one observed prediction pattern on this sample.

The compiled search at Low effort made 37 errors on 20,000 validation shots during development. The grading environment ran the correlated matching fallback, which made 49 on those validation shots. A diagnostic copy confirmed the branch by raising a unique error there. All reported grades use the unmodified submissions.

## How often did two models diagnose and improve?

We asked whether the **same submission** passed all five grading checks, matched the simulator’s report fields exactly and made fewer logical errors than the strongest archived non-oracle reference for its task. We checked model adequacy, scope, mechanism, stationarity and the exact affected sites for local and moving faults. We required at most 40 recorded tool starts and a completion for each start. A failed command can have a completion record. The [original audit](qec-tool-budget.md#can-one-submission-both-diagnose-and-improve) explains the checks. Of 296 grades, 18 exceeded the start limit and another 30 lacked complete records. The published grades remain intact.

| Model and effort selection | Grades | Eligible | Qualifying submissions | Tasks with ≥1 qualifying model | Tasks with ≥2 qualifying models |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nine model IDs, all available efforts | 296 | 248 | 102 | 15/15 | 15/15 |
| High only, seven model IDs graded on all tasks | 105 | 96 | 39 | 13/15 | 9/15 |
| High only, four model IDs eligible on all tasks | 60 | 60 | 21 | 8/15 | 7/15 |

Each model counts once per task in the last two columns. The rows overlap. The seven-model comparison includes GPT-6 Astra and Sol, GPT-6.1 Sol and Terra, GPT-6.2 Astra and Sol, and GPT-6.3 Astra. The four-model comparison retains GPT-6 Sol, GPT-6.1 Terra, GPT-6.2 Astra and GPT-6.3 Astra.

Task 13 illustrates why pooling efforts changes coverage. GPT-6.2 Astra at Extra-high and GPT-6.3 Astra at Low made 1,175 and 1,176 errors respectively against 1,313 for the reference. Both qualified. No submission qualified on Task 13 or Task 02 in the seven-model High comparison. Pooling efforts gives a model more opportunities to qualify. These are observed results on shared simulated shots with a retrospectively selected comparator. They do not establish independent replication or show that an accurate report caused a better repair.

### Do two models qualify at the same effort?

**Nine of 15 tasks had two qualifying models at a common effort level.** Pooling all efforts gives 15 of 15. For example, the two qualifying submissions on Task 13 used different effort levels. Each of the nine tasks with a common effort had two qualifiers at High. Searching the other five levels added no further tasks.

This follow-up uses the [same 296 frozen grades](https://github.com/itsloganmann/quantum-agent-bench-public/blob/6ecabd8ba18e4ef77e6c1efa36206f4bf90948a7/data/audits/codex-52-task-effort-scores.csv). For each task and effort we counted model IDs with complete records within the tool budget. To qualify, one submission had to pass the five checks, diagnose the simulated condition exactly and make fewer logical errors than the strongest archived reference without oracle access. Unlike the seven-model panel above, each row below includes every available model at that effort, even if other tasks have missing grades.

| Effort | Grades | Eligible | Qualifying | Tasks with at least two eligible models | Of those, tasks with at least two qualifying models |
| --- | ---: | ---: | ---: | ---: | ---: |
| Low | 44 | 36 | 19 | 14 | 5 |
| Medium | 34 | 27 | 13 | 10 | 4 |
| High | 130 | 119 | 39 | 15 | 9 |
| Extra-high | 29 | 20 | 15 | 6 | 4 |
| Max | 29 | 25 | 9 | 11 | 3 |
| Ultra | 30 | 21 | 7 | 8 | 1 |

**How to check.** In the [90-row table](../data/audits/qec-same-effort-6ecabd8.csv), keep rows with at least two qualifying models and count distinct tasks. They are 01, 04–10 and 12. Requiring two different qualifying error counts gives the same nine. Requiring both models to prevent at least ten net errors each removes Task 12, leaving eight. Ten errors is a descriptive sensitivity check, not a statistical threshold.

Task 01 is an unchanged control. Task 08 used the restricted prompt. Models shared 300,000 simulated grading shots within each task. Effort labels do not equalize compute or time across models. Coverage varies, and these comparisons cannot show that changing the effort caused a better repair.

## Which decoder ran on Task 03 at Medium effort?

GPT-6.3 Astra correctly reported unchanged noise and passed all five checks. The **68.64%** score measures the reduction in logical errors relative to ordinary matching. This stationary control tests decoder choice without an injected change.

| Decoder on the same 300,000 grading shots | Errors | Errors fixed by Medium | Errors introduced by Medium |
| --- | ---: | ---: | ---: |
| Ordinary nominal matching | 169 | 137 | 21 |
| Nominal correlated matching | 53 | 0 | 0 |
| Fitted pairwise matching | 52 | 6 | 7 |
| GPT-6.3 Astra Medium | 53 | | |

Low, Medium and High agreed with nominal correlated matching on every replayed shot. The one-error deficit against the fitted decoder came from 13 disagreements.

**What ran where?** The agent observed two errors on 20,000 validation shots with its compiled search available. The grader replay made four on those same validation shots. In a temporary copy we raised a distinct exception only when the decoder found ambiguous shots and could not load the search engine. Both validation and grading replays reached that branch. The unmodified replay used the correlated fallback and reproduced the official grade. The agent’s separate timing test repeated visible inputs. Neither that test nor its separate nominal simulation measures how the compiled search would score on the frozen grading set.

## Low effort on the unchanged Task 03

GPT-6.3 Astra correctly reported no change and passed all five checks. Its compiled search made one error on the 20,000 simulated validation shots during development. The same submission made four errors on those shots in the grading environment. A diagnostic copy that raised a distinct error when the compiled library was unavailable confirmed that the grader reached the fallback. Only the unmodified submission contributed a grade.

On 300,000 frozen simulated grading shots, Low, High and nominal correlated matching agreed on every prediction. Each made 53 errors. Low corrected 137 and introduced 21 relative to ordinary matching (169 errors), a **68.64%** error reduction. Against the pairwise decoder fitted on unlabeled deployment data (52 errors), Low corrected six and introduced seven. The one-error difference on this sample gives no evidence of an improvement over that reference.

## Which decoder ran on Task 02 at Medium effort?

GPT-6.3 Astra correctly reported that the simulated noise was unchanged. It passed all five checks. Its score of **62.79%** measures the reduction in logical errors relative to ordinary matching on this one task.

| Decoder on the same 300,000 grading shots | Errors | Errors fixed by Medium | Errors introduced by Medium |
| --- | ---: | ---: | ---: |
| Ordinary nominal matching | 172 | 133 | 25 |
| Nominal correlated matching | 64 | 0 | 0 |
| Fitted pairwise matching | 63 | 7 | 8 |
| GPT-6.3 Astra Medium | 64 | | |

Low, Medium and High agreed with nominal correlated matching on every replayed shot. The one-error difference against fitted pairwise matching hides 15 disagreements. This task tests behavior under stable conditions. It supplies no evidence of recovery from a change.

**Validation and grading used different execution conditions.** The agent logged three errors on 20,000 validation shots in its own environment. Replaying that submission on the same validation shots inside the grader produced four errors, matching the correlated fallback. A temporary copy raised a distinct exception only when ambiguous shots were present and the compiled search was unavailable. Both validation and grading replays reached that branch. The unmodified replay reproduced the official grade. We have no separate grade for the compiled search. Only Medium adds a grade here.

## Low effort on the unchanged Task 02

GPT-6.3 Astra correctly reported no change and passed all five checks. Its Low-effort submission used a compiled likelihood search when available and nominal correlated matching otherwise. In development both methods made four errors on 20,000 simulated validation shots, but disagreed on four predictions. The model also generated a separate 300,000-shot simulation. Neither development sample determined the grade.

To identify the path used during grading, we made an isolated copy that raised a distinct error on entry to the fallback. The grader returned that error. On the 300,000 frozen simulated grading shots, the unmodified Low submission, High and nominal correlated matching agreed on every prediction. Each made 64 errors. Low corrected 133 errors and introduced 25 relative to ordinary nominal matching (172 errors), a **62.79%** reduction. Against the pairwise decoder fitted on unlabeled deployment data (63 errors), Low corrected seven and introduced eight. The one-error difference describes this sample only.

## Which decoder ran on Task 01 at Medium effort?

GPT-6.3 Astra correctly reported that the simulated noise was unchanged. Its program included a compiled search and a fallback to nominal correlated matching. The two paths gave different results on the **same 20,000 validation shots**.

| Evaluation | Errors | Shots |
| --- | ---: | ---: |
| Validation, compiled search available in the agent’s log | 37 | 20,000 |
| Validation, unchanged submission replayed in the grader | 47 | 20,000 |
| Grading, submitted decoder | 749 | 300,000 |
| Grading, ordinary nominal matching | 1,004 | 300,000 |
| Grading, nominal correlated matching | 749 | 300,000 |
| Grading, fitted pairwise matching | 734 | 300,000 |

We tested a temporary copy that raised a distinct error only when the compiled search was unavailable and the entire batch would use the fallback. Both the validation and grading replays reached that branch. Unmodified replays reproduced every nominal correlated prediction on both sets. The compiled validation count comes from the original run log. Its performance on the hidden grading shots is unknown.

Medium passed all five checks and scored **25.40%**. Against ordinary matching it fixed 480 errors and introduced 225. Against fitted pairwise matching it fixed 53 and introduced 68. Low, Medium and High made identical predictions in replay on all 300,000 grading shots. These results measure decoder performance under unchanged noise. Only Medium adds a new grade.

## Low effort on the unchanged Task 01

GPT-6.3 Astra correctly reported no change and passed all five checks. Its Low-effort decoder had two paths. In the model’s development environment the decoder made 36 errors on 20,000 validation shots. Replaying the same inputs under the grader gave 47 errors, exactly matching nominal correlated decoding. To test which path ran, we made a copy that stopped with a unique error if it reached the fallback. The grader produced that error on the frozen test inputs. We kept the original submission and grade.

On the same 300,000 simulated grading shots, Low, High and nominal correlated matching agreed on every prediction. Each made 749 errors. Against ordinary nominal matching (1,004 errors), Low corrected 480 and introduced 225, a **25.40%** reduction in errors. Against the stronger pairwise decoder fitted on the unlabeled deployment sample (734 errors), Low corrected 53 and introduced 68. The model avoided a false alarm, but the submitted decoder made 15 more errors than that reference.

## Low and High effort on Error Correction 12

GPT-6.3 Astra at Low and High effort produced identical predictions on all 300,000 original simulated grading shots. Each made 353 logical errors and passed all five checks. The Low submission used 28 recorded tool calls with 28 completion records. The two programs earned the same 64.31% reduction against ordinary matching’s 989 errors.

Adaptive correlated matching made 361 errors. On the same shots, each submission corrected 25 of those errors and introduced 17. This eight-error margin describes one shared sample. It provides no independent replication or evidence that changing effort improves performance. The separate [Ultra attempt](qec-tool-budget.md#a-separate-exclusion) remains unscored.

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

GPT-6.3 Astra correctly identified the moving fault and passed all five checks. It made 1,425 logical errors on 300,000 frozen simulated shots. Its **47.69%** score measures the reduction from ordinary nominal matching. Adaptive correlated matching, the strongest archived non-oracle reference, made 1,474 errors on the same shots. A [paired replay](#did-tied-decoders-make-the-same-mistakes-on-task-10) traced the 49-error difference to 141 errors fixed and 92 introduced.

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

On 300,000 frozen simulated shots the decoder made 1,245 logical errors. Adaptive correlated matching, the strongest archived non-oracle reference, made 2,092. A later [paired replay](#what-improved-on-task-08) found that High fixed 1,143 adaptive errors and introduced 296.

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

The submission inferred moving fault states from the ordered offline shot batch and routed shots to correlated matching graphs. It included optional compiled refinement. The [sandbox replay](#which-repairs-changed-between-low-and-high-effort) reproduced the grade with portable matching alone. The one-error margin over adaptive matching is descriptive for this frozen sample. Its practical significance has not been established.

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
