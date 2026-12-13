# Calibration history

[Benchmark guide](README.md) · [Matched high-effort scores](codex-51-task-high-effort.md)

Each table uses the task versions available for that study. The 51-task comparisons exclude option pricing. Compare models within a table.

## Operating windows on 51 tasks

GPT-6.2 Astra and GPT-6.2 Sol each scored below 80.0% on all 51 tasks at high reasoning effort. Each task has equal weight.

| Model | Total tasks | Mean score | Highest task score | Control pulses | Readout | Error correction | Showcase | Physical hardware |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.2 Astra | 51 | 59.6% | 75.3% | 61.2% | 68.3% | 46.7% | 66.6% | 65.7% |
| GPT-6.2 Sol | 51 | 61.0% | 77.0% | 64.2% | 68.8% | 47.7% | 66.6% | 65.7% |

The 51 tasks include 15 control-pulse, 15 readout, 15 error-correction, five showcase, and one physical-hardware task. The seven revised control-pulse tasks score the fraction of simulated gates that meet a fidelity threshold. The eleven revised readout tasks score how often a rule assigns the correct prepared state on new measurements. These 18 task versions have separate scores from their predecessors.

The revised tasks account for 36 evaluation rollouts. Every rollout was scored and reviewed, with 288 of 288 checks that lost credit linked to the submitted choice. The report separates failures observed under the best available policy from additional failures due to the chosen policy.

[All 51 task scores](../data/audits/benchmark-operating-windows-51.json) · [PNG scorecard](quantum-agent-bench-51-scores.png) · [Failure analysis](../data/audits/operating-window-failures.json) · [Task design and Harbor runner](../integrations/harbor/followup/operating_windows/README.md)

Earlier results: [prior 51-task calibration](../data/audits/benchmark-band-51.json) · [previous control-pulse review](../data/audits/control-pulse-band-failures.json).

## Showcase calibration

All eight Codex models completed the five revised showcase tasks on the same held-out cases at high effort. They tied on four tasks. On the post-quantum migration task, GPT-5.6 Luna scored 62.29% and the other seven scored 66.58%. [Task versions and scores](../integrations/harbor/followup/band/README.md)

## Earlier 51-task calibration

GPT-6.2 Astra was the preselected model for the 67% target. GPT-6.2 Sol was the second calibration model. Each task has equal weight. Both models ran at high reasoning effort.

| Model | Original 51-task mean | Revised 51-task mean | Revised control-pulse task |
| --- | ---: | ---: | ---: |
| GPT-6.2 Astra | 67.4% | 66.6% | 87.8% |
| GPT-6.2 Sol | 65.2% | 65.6% | 99.6% |

The revision uses fresh evaluations for seven tasks. One control-pulse task now asks the agent to repair two simulated devices, one with a drive-gain change and the other with gain and compression. The [five showcase revisions](../integrations/harbor/followup/README.md#independent-evaluation-of-the-revised-tasks) use an independent simulator seed. The [revised hardware task](../integrations/harbor/hardware_readout/README.md#discordant-measurements) tests probabilities on disagreeing readouts from a new physical Garnet job.

All 14 new rollouts were scored and reviewed. Reviewers linked 69 of 69 checks that lost credit to the submitted decision. [Versioned scores, coverage, and failure counts](../data/audits/benchmark-calibration-51.json)

## Original 45-task results

All **495 rollouts** on the 45 tasks were scored and reviewed, one rollout per task for each of 11 Codex model settings at high reasoning effort. Control-pulse and readout scores are mean rubric percentages on held-out measurements. Error correction reports the mean percentage of nominal logical errors avoided, with negative improvements counted as zero. Its joint pass rate is the percentage of tasks that cleared both the diagnosis and repair checks. [Audited results](../data/audits/three-environment-results.json) · [Failure analysis](failure-analysis/index.html)

In the 15-task error-correction suite, at least one submission reduced logical errors relative to the nominal decoder on each task. Of 165 rollouts, 124 reduced errors, 13 matched the nominal error rate, 18 increased errors, and 10 had no scorable decoder. The archived four-case Kaggle v2 pilot used a different task and rubric. Two cases were unchanged controls, two scored diagnosis only, and zero qualified for repair credit. [December 8 paired pilot results](../paper/2026-12-08-correction/)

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

The Kaggle pilots and 16-case hosted runs use separate scoring rubrics from the local study. [Replayed pilot results](kaggle-benchmarks-port.md#additional-public-pilot-results) · [16-case hosted results](kaggle-benchmarks-port.md#additional-hosted-results-december-2026)

## Earlier showcase task versions

The earlier Harbor tasks include four simulator probes with methodological inspiration from [the formal-math release](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/README.md) and one post-quantum cryptography migration plan for a fictional lab.

| Task | Inspiration | GPT-6.2 Astra | GPT-6.2 Sol |
| --- | --- | ---: | ---: |
| [Control-pulse calibration budget](../integrations/harbor/followup/tasks/pulse-budget-v2/instruction.md) | [Quasi-polynomial quantum algorithms](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) | 92.7% | 92.7% |
| [Detector-format transfer](../integrations/harbor/followup/tasks/detector-transfer-v2/instruction.md) | [Search SVP to SIS and LWE](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/02-search-svp-to-sis-and-lwe.pdf) | 98.8% | 98.8% |
| [Readout validity window](../integrations/harbor/followup/tasks/readout-window-v1/instruction.md) | [Converse of the dual attack](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/03-converse-of-the-dual-attack.pdf) | 86.6% | 74.6% |
| [Control-pulse retune](../integrations/harbor/followup/tasks/pulse-retune-v2/instruction.md) | [Classical public-key encryption from GapSVP](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/04-pke-from-gapsvp-classical.pdf) | 85.8% | 85.8% |
| [Post-quantum cryptography migration](../integrations/harbor/followup/tasks/pqc-migration-v3/instruction.md) | [NIST migration guidance](https://csrc.nist.gov/pubs/ir/8547/final) | 98.0% | 98.2% |

These scores come from 10 final-version calibration rollouts and 128 case reviews. Both models ran each task at high reasoning effort. Reviewers traced all 43 failed rubric checks to the relevant submitted decision. [Independent evaluations of the revised showcase tasks](../integrations/harbor/followup/README.md#independent-evaluation-of-the-revised-tasks).

## Earlier physical-hardware results

The first version asks the agent to infer a qubit's preparation from three successive readings. The evaluation uses 4,096 shots created using IQM Resonance on the physical Garnet processor, with 2,048 shots for calibration and 2,048 held out for grading. GPT-6.2 Astra and GPT-6.2 Sol both scored **98.9%**. [Task and failure analysis](../integrations/harbor/hardware_readout/README.md)

The second version scored **89.9%** for Astra and **89.8%** for Sol on disagreeing reads in a fresh physical run. [Revised hardware task and scores](../integrations/harbor/hardware_readout/README.md#discordant-measurements)
