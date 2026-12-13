# Development cases and earlier decoder audits

[All decoder studies](qec-baseline-calibration.md) · [Tool limits](qec-tool-budget.md)

## Initial development check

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
