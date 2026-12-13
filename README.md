# Quantum Agent Bench

Can an AI agent detect drift, choose a repair and show that it worked?
Quantum Agent Bench tests these decisions in simulation and on archived quantum hardware measurements.
Executable graders check submissions on held-out cases.

[Explore the benchmark](https://quantum-agent-bench.pages.dev/) · [Replay eight cases](docs/readout-release.md) · [Read the paper](paper/2026-12-12-preprint/Quantum_Agent_Bench_Preprint.pdf) · [Browse the evidence](docs/README.md)

## Tasks

| Task family | Count | Decision |
| --- | ---: | --- |
| [Control pulses](integrations/harbor/followup/operating_windows/) | 15 | Which pulse adjustment restores gate fidelity? |
| [Error correction](docs/qec-baseline-calibration.md) | 15 | Which decoder reduces logical errors on new measurements? |
| [Readout](envs/readout_drift/TASK.md) | 15 | How should the agent classify qubit states after drift? |
| [Calibration and decoder probes](integrations/harbor/followup/band/) | 4 | Can the agent recover from missing data or retune under a budget? |
| [Post-quantum migration](integrations/harbor/followup/band/tasks/pqc-migration-v5/instruction.md) | 1 | How should a team migrate its cryptography? |
| [European call pricing](docs/quant-finance-pilot.md) | 1 | How accurately does a simulated circuit price an option? |
| [Hardware readout](docs/garnet-replay.md) | 1 | Which state was prepared on IQM Garnet? |

## Reading a score

On [pulse task 12](docs/eight-decisions.md#task-12), two agents each achieved 69.65% success.
Even with hindsight, no available choice improved that result.
On [task 10](docs/eight-decisions.md#task-10), a fixed engineering rule recovered 244 more operations than either agent.
The comparison tells us which misses a better decision could prevent.

## Current calibration

The [score matrix](data/audits/codex-52-task-effort-scores.csv) covers 52 task versions and nine models.
It contains 1,652 verified grades, 1,028 settings without a grade and 24 unscored attempts.
We exclude blank scores from means. Thirteen model and effort combinations have grades on all 52 tasks.

The original eight models share high-effort grades on 47 tasks. GPT-6.2 Sol led that subset with a mean of 62.79%.
The [earlier 51-task study](docs/codex-51-task-high-effort.md) excluded pricing and compared 46 shared tasks.

[Failure analysis](https://quantum-agent-bench.pages.dev/analysis/) · [Calibration history](docs/score-history.md) · [Practice data](training/small-decisions-v1/)

<details>
<summary>Earlier studies</summary>

- <a id="showcase-calibration"></a>[Showcase calibration](docs/score-history.md#showcase-calibration)
- <a id="earlier-51-task-calibration"></a>[Earlier 51-task calibration](docs/score-history.md#earlier-51-task-calibration)
- <a id="original-45-task-results"></a>[Original 45-task results](docs/score-history.md#original-45-task-results)
- <a id="earlier-showcase-task-versions"></a>[Earlier showcase task versions](docs/score-history.md#earlier-showcase-task-versions)
- <a id="earlier-physical-hardware-results"></a>[Earlier physical-hardware results](docs/score-history.md#earlier-physical-hardware-results)

</details>

## QAB Small

[QAB Small](https://github.com/itsloganmann/qab-small) is a separate post-training dataset with [1,152 labeled training decisions](https://github.com/itsloganmann/qab-small/blob/main/train.jsonl) and [576 evaluation prompts](https://github.com/itsloganmann/qab-small/blob/main/eval.jsonl).
The splits use different simulations of the same 18 pulse and readout designs. [Pilot results and costs](https://github.com/itsloganmann/qab-small/blob/main/results/03B.md) are reported separately from the 52-task leaderboard.

## Software and licensing

Logan Mann and Pranav Reddy, UC Santa Barbara.
[Citation and revisions](paper/2026-12-12-preprint/) · [Zenodo v2](https://doi.org/10.5281/zenodo.25131643) · [Run the site](site/README.md)

The [license](LICENSE) and [notice](NOTICE) cover the public software. The data and papers have separate terms.

## Inference support

[bf16.ai](https://bf16.ai) provided in-kind inference credits for public benchmark cases.
