# 51-task Codex scorecard

Eight models each attempted 51 tasks at high effort. Five decoder rollouts had no measurable grade. The table reports 403 scores across 408 rollouts. Use the 46 shared tasks to compare means.

The study includes 15 tasks each in pulse control, error correction and readout, five showcase tasks and one IQM Garnet task. The [52-task matrix](../data/audits/codex-52-task-effort-scores.csv) adds option pricing.

[Open the per-task PNG](quantum-agent-bench-51-eight-codex-high.png) · [Download the unrounded scores and task versions](../data/audits/benchmark-51-eight-codex-high.json)

| Model ID | Tasks graded | Mean on the same 46 tasks | Mean across all 51 |
| --- | ---: | ---: | ---: |
| `gpt-6.2-astra` | 51 | 60.80% | 59.62% |
| `gpt-6.2-sol` | 51 | 62.31% | 60.97% |
| `gpt-6.1-terra` | 51 | 53.62% | 53.19% |
| `gpt-6.1-sol` | 51 | 59.05% | 58.57% |
| `gpt-6-astra` | 51 | 61.55% | 60.43% |
| `gpt-6-sol` | 51 | 50.77% | 48.32% |
| `gpt-6-luna` | 50 | 39.73% | n/a |
| `gpt-5.6-luna` | 47 | 41.36% | n/a |

Each task has equal weight in a mean. The shared 46-task column uses the same tasks for each model. Each task uses its version-specific rubric. Error-correction grades measure the fraction of logical errors avoided relative to the nominal decoder, with negative improvement counting as zero. Unscored rows appear as `n/a` in the PNG and `null` in the JSON.

The combined results use 25 original task versions, [18 operating-window v2 tasks](../integrations/harbor/followup/operating_windows/README.md#matched-codex-models), two mixed-device v3 pulse tasks, [five showcase tasks](../integrations/harbor/followup/band/README.md#eight-model-comparison) and [the original Garnet data](garnet-replay.md#eight-models-on-the-original-acquisition). The eight-model release adds coverage on the same archived versions.

Four scores reached 80% on three readout tasks on their original versions. GPT-6.1 Terra scored 83.3% on Readout 07. GPT-6 Astra scored 90.0% on Readout 09 and 80.5% on Readout 13. GPT-6 Sol scored 80.8% on Readout 13.

## Matched medium effort on ten earlier tasks

GPT-6.2 Astra and GPT-6.2 Sol each ran six earlier control-pulse tasks and four earlier readout tasks at medium effort. Every grade replayed on the exact inputs and scorers used for its high-effort comparison. These ten versions use a different rubric and task mix from the operating-window and mixed-device comparisons.

| Task | Astra medium | Astra high | Sol medium | Sol high |
| --- | ---: | ---: | ---: | ---: |
| Control pulses 01 | 65.65% | 62.30% | 13.08% | 63.58% |
| Control pulses 02 | 0.00% | 27.06% | 59.29% | 58.08% |
| Control pulses 08 | 50.25% | 49.99% | 45.39% | 45.46% |
| Control pulses 09 | 50.00% | 50.00% | 71.16% | 76.97% |
| Control pulses 14 | 63.98% | 60.59% | 71.18% | 43.39% |
| Control pulses 15 | 44.14% | 48.44% | 44.12% | 44.13% |
| Readout 03 | 57.13% | 64.08% | 45.04% | 43.32% |
| Readout 07 | 80.75% | 46.50% | 35.75% | 73.50% |
| Readout 09 | 58.62% | 59.17% | 65.23% | 68.53% |
| Readout 13 | 0.00% | 28.61% | 20.20% | 22.16% |
| Mean | 47.05% | 49.67% | 47.04% | 53.91% |

At medium effort, Astra scored 80.75% on Readout 07. Its Control pulses 02 and Readout 13 submissions earned zero. The pulse submission recovered no repair or diagnosis credit. On Readout 13, both change calls failed their gate, including one case where the submitted classifier would otherwise have earned partial repair credit.

The review traced 60 rubric checks that lost credit to the submitted response. Fifty-nine had a specific final field, and one could only be tied to the full answer. Each model and effort has one rollout per task.

### GPT-6.1 Terra and Sol at medium effort on ten earlier tasks

Twenty matched medium-effort grades independently replayed on the same six earlier control-pulse and four earlier readout tasks used above. Each task contributes equally to the overall mean.

| Model ID | Control pulses | Readout | Overall |
| --- | ---: | ---: | ---: |
| `gpt-6.1-terra` | 10.96% | 63.73% | 32.07% |
| `gpt-6.1-sol` | 42.63% | 50.25% | 45.68% |

Three of Terra’s pulse scores rounded to 0.00%. All 62 rubric checks that lost credit link to the submitted answers. These grades use the earlier task versions and their original rubrics.

### GPT-6.1 Terra and Sol at ultra effort on ten earlier tasks

The batch attempted the same ten original pulse and readout tasks for each model. We replayed all 16 eligible grades. Terra has ten grades and Sol has six. Four Sol attempts triggered tool-registry calls and remain unscored under the original tool-free protocol. We traced 62 lost grading checks to the submitted decisions.

On the six tasks with grades for both models, Terra averaged 30.34% and Sol averaged 53.11%. Each of these six tasks has equal weight.

| Task | GPT-6.1 Terra | GPT-6.1 Sol |
| --- | ---: | ---: |
| Control pulses 01 | 13.43% | 62.21% |
| Control pulses 02 | 0.00% | Unscored |
| Control pulses 08 | 13.74% | Unscored |
| Control pulses 09 | 0.00% | Unscored |
| Control pulses 14 | 12.87% | Unscored |
| Control pulses 15 | 0.00% | 75.09% |
| Readout 03 | 28.52% | 59.14% |
| Readout 07 | 60.75% | 48.75% |
| Readout 09 | 71.83% | 59.72% |
| Readout 13 | 7.50% | 13.75% |

### GPT-6.1 Terra and Sol at extra-high effort on ten earlier tasks

The batch attempted the same ten original pulse and readout tasks for each model. We independently replayed all 17 eligible grades. Terra has ten grades and Sol has seven. Sol has three unscored attempts, two after tool-registry calls and one after a timeout. We linked all 54 grading deductions to final submitted decisions.

On the seven tasks with grades for both models, Terra averaged 35.59% and Sol averaged 54.96%. Each shared task has equal weight.

| Task | GPT-6.1 Terra | GPT-6.1 Sol |
| --- | ---: | ---: |
| Control pulses 01 | 14.05% | 62.36% |
| Control pulses 02 | 0.00% | Unscored |
| Control pulses 08 | 45.45% | 46.88% |
| Control pulses 09 | 71.68% | 21.63% |
| Control pulses 14 | 60.45% | Unscored |
| Control pulses 15 | 40.00% | Unscored |
| Readout 03 | 48.12% | 58.36% |
| Readout 07 | 23.33% | 35.25% |
| Readout 09 | 46.51% | 90.00% |
| Readout 13 | 0.00% | 70.20% |

### GPT-6.1 Terra and Sol at max effort on ten earlier tasks

The batch attempted the same ten original pulse and readout tasks for each model. We independently replayed all 15 eligible grades. Terra has 8 grades and Sol has 7. 5 attempts remain unscored under the tool-free protocol. We linked all 43 grading deductions to final submitted decisions.

On the 6 tasks with grades for both models, Terra averaged 54.59% and Sol averaged 50.41%. Each shared task has equal weight.

| Task | GPT-6.1 Terra | GPT-6.1 Sol |
| --- | ---: | ---: |
| Control pulses 01 | 62.07% | Unscored |
| Control pulses 02 | 26.33% | 26.42% |
| Control pulses 08 | 69.39% | 54.81% |
| Control pulses 09 | 58.63% | 71.64% |
| Control pulses 14 | 89.34% | Unscored |
| Control pulses 15 | 44.13% | 44.14% |
| Readout 03 | 49.53% | 58.38% |
| Readout 07 | Unscored | 35.25% |
| Readout 09 | 79.54% | 47.06% |
| Readout 13 | Unscored | Unscored |

### GPT-6.1 Sol recovery on earlier control-pulse tasks

Seven previously unscored settings were run again on the same inputs and rubric in a separate execution using Codex CLI 0.175.0. All three extra-high attempts and two of four ultra attempts produced verified grades. Two ultra attempts remain unscored because they emitted tool events. The replay linked 10 grading deductions to final submissions. The original attempts and their execution records remain in their respective tables.

| Task | Effort | Recovery score |
| --- | --- | ---: |
| Control pulses 02 | Extra-high | 26.42% |
| Control pulses 14 | Extra-high | 64.18% |
| Control pulses 15 | Extra-high | 40.00% |
| Control pulses 02 | Ultra | Unscored |
| Control pulses 08 | Ultra | 45.40% |
| Control pulses 09 | Ultra | Unscored |
| Control pulses 14 | Ultra | 83.57% |

### Matched low effort

All 20 low-effort grades replayed on those same ten task versions. The comparison keeps the original task weights.

| Task | Astra low | Sol low |
| --- | ---: | ---: |
| Control pulses 01 | 0.15% | 62.26% |
| Control pulses 02 | 0.00% | 26.74% |
| Control pulses 08 | 49.05% | 51.28% |
| Control pulses 09 | 50.93% | 21.69% |
| Control pulses 14 | 39.63% | 16.86% |
| Control pulses 15 | 47.61% | 44.13% |
| Readout 03 | 33.18% | 59.28% |
| Readout 07 | 83.25% | 87.50% |
| Readout 09 | 53.67% | 15.00% |
| Readout 13 | 7.50% | 14.79% |
| Mean | 36.50% | 39.95% |

On Readout 07, Astra scored 83.25% and Sol scored 87.50%, above the difficulty target. Astra also scored zero on Control pulses 02. The review tied all 67 checks that lost credit to the submitted response, including 66 to named final fields. These are single rollouts for each model, task and effort.


### Matched extra-high effort

All 20 extra-high grades replayed from the same ten earlier versions, prompts and graders.

| Task | Astra extra-high | Sol extra-high |
| --- | ---: | ---: |
| Control pulses 01 | 65.23% | 19.72% |
| Control pulses 02 | 98.62% | 26.97% |
| Control pulses 08 | 48.91% | 45.46% |
| Control pulses 09 | 77.44% | 79.72% |
| Control pulses 14 | 75.96% | 59.78% |
| Control pulses 15 | 84.22% | 47.66% |
| Readout 03 | 61.86% | 60.99% |
| Readout 07 | 43.75% | 56.25% |
| Readout 09 | 76.24% | 76.24% |
| Readout 13 | 16.83% | 30.29% |
| Mean | 64.91% | 50.31% |

Astra scored 98.62% on Control pulses 02 at extra-high effort. At low and medium effort it earned zero on the same inputs and rubric. The extra-high reply earned full diagnosis credit and nearly all the available pulse repair credit. These are single rollouts for each model and setting.

Review traced 58 rubric checks that lost credit back to their terminal replies. 58 had a specific final response field.

### Matched max effort

All 20 max-effort grades replayed on the same ten earlier versions, prompts and graders. Fourteen initial attempts timed out and have no grade. Their matched replacements completed on the same settings and provide the scores shown here.

| Task | Astra max | Sol max |
| --- | ---: | ---: |
| Control pulses 01 | 67.94% | 62.26% |
| Control pulses 02 | 97.90% | 0.00% |
| Control pulses 08 | 58.27% | 45.46% |
| Control pulses 09 | 58.67% | 73.32% |
| Control pulses 14 | 67.75% | 64.18% |
| Control pulses 15 | 81.60% | 44.13% |
| Readout 03 | 68.61% | 80.24% |
| Readout 07 | 47.25% | 53.00% |
| Readout 09 | 80.09% | 72.94% |
| Readout 13 | 18.80% | 29.17% |
| Mean | 64.69% | 52.47% |

Astra earned 97.90% on Control pulses 02. Sol earned zero on the same task because its submitted diagnosis and pulse earned zero credit. Review tied all 56 checks that lost credit to fields in the final replies. These are single-rollout scores per model, task and effort.

### Matched ultra effort

All 20 ultra-effort grades replayed on the same ten earlier versions, prompts and graders.

| Task | Astra ultra | Sol ultra |
| --- | ---: | ---: |
| Control pulses 01 | 62.29% | 62.36% |
| Control pulses 02 | 26.96% | 58.38% |
| Control pulses 08 | 48.36% | 83.47% |
| Control pulses 09 | 74.57% | 51.30% |
| Control pulses 14 | 25.04% | 65.32% |
| Control pulses 15 | 48.80% | 0.00% |
| Readout 03 | 56.49% | 72.38% |
| Readout 07 | 48.75% | 33.25% |
| Readout 09 | 86.15% | 74.04% |
| Readout 13 | 24.68% | 24.68% |
| Mean | 50.21% | 52.52% |

On Control pulses 15, Sol earned zero diagnosis and pulse repair credit. Review tied all 62 checks that lost credit to the fields in the final replies. These are single-rollout scores per model, task and effort.
