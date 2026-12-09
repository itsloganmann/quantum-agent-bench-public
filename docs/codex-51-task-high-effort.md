# 51-task Codex scorecard

Eight Codex models ran the 51-task comparison at **high reasoning effort**. The scorecard covers 15 control-pulse, 15 error-correction, 15 readout, five showcase and one IQM Garnet task. Research reviewed all 408 rollouts. Five decoder rollouts had no measurable grade, leaving 403 scores.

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
