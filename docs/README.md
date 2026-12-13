# Quantum Agent Bench studies

[Benchmark](../README.md) · [Task coverage](https://quantum-agent-bench.pages.dev/#task-coverage) · [Paper and citation](../paper/2026-12-12-preprint/)

## Run a task

- [Replay eight readout cases](readout-release.md) with the [software release](https://doi.org/10.5281/zenodo.24754604) and [synthetic data](https://doi.org/10.5281/zenodo.24873733). The [fixed replay kit](https://qab-replay-43dae2.pages.dev/review/43dae23fb4b5/quantum-agent-bench-readout-replay.zip) includes expected results.
- Inspect a [sample prompt](../envs/readout_drift/TASK.md) or the [Harbor tasks](../integrations/harbor/followup/).
- Check a [Stim and Cirq round trip](stimcirq-replay.md#independent-replay).

## Compare results

| Question | Evidence |
| --- | --- |
| Which tasks have comparable grades? | [52-task matrix](../data/audits/codex-52-task-effort-scores.csv) · [51-task comparison](codex-51-task-high-effort.md) · [Version history](score-history.md) |
| Could a different pulse have helped? | [Three worked examples](eight-decisions.md) · [All operating windows](../integrations/harbor/followup/operating_windows/) |
| Did a decoder beat a known method? | [Baseline comparisons](qec-baseline-calibration.md) · [Tool limits](qec-tool-budget.md) |
| Which checks failed? | [Interactive report](https://quantum-agent-bench.pages.dev/analysis/) · [Classification rules](failure-taxonomy.md) · [Reading a trace](failure-analysis/) |
| Do readout rules transfer to fresh shots? | [IQM Garnet results](garnet-replay.md) · [Hardware procedure](../integrations/harbor/hardware_readout/) |
| How does pricing error depend on the grid? | [Simulation and hardware](quant-finance-pilot.md) · [Public examples](../integrations/harbor/followup/quant_finance_v0/) |
| Which probes separated models? | [Two current probes and historical results](../integrations/harbor/followup/band/) |
| Does tuning improve change detection? | [Adapter experiment](post-training-smoke.md) · [Separate training data](../training/small-decisions-v1/) |

## Public replays

[Kaggle](kaggle-benchmarks-port.md) · [AI Commons](ai-commons-readout.md) · [UCSB College IT](ucsb-college-it-evaluation.md) · [Cloudflare Workers AI](cloudflare-workers-ai-evaluation.md)

The inputs, response limits and grading rules vary by study. Compare results only when those conditions match.

## Earlier records

[Original specification](benchmark-spec-2026-11-01.md) · [November preprint](https://doi.org/10.5281/zenodo.24766459) · [Pinned source](https://github.com/pkarakala/qec-drift-bench/tree/7c3804ca5e02063c8e378926e0d2830d945e7161/mismatch) · [December correction](../paper/2026-12-08-correction/)
