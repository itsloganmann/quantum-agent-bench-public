# Quantum Agent Bench: Diagnosis and Repair under Simulated Hardware Drift

Logan Mann and Pranav Reddy · University of California, Santa Barbara · December 12, 2026

[Read the preprint (PDF)](Quantum_Agent_Bench_Preprint.pdf) · [Cite version 2 on Zenodo](https://doi.org/10.5281/zenodo.25131643)

How often does an agent that diagnoses a fault correctly also deliver a working repair? Across 1,955 selected episodes on 85 simulated surface-code tasks, 1,159 submitted reports gave the correct diagnosis. Of the 1,158 with a scorable decoder, 631 missed the recovery criterion. Requiring a correct submitted report and sufficient repair gives 527 joint passes. The frozen scorer counted two additional passes through defaults on missing reports.

Nine figures trace the task, scoring and failure analysis. Appendix E reports results by configuration and fault family, including how missing runs and the tool limit affect interpretation. Section 7 describes the [separate December 12 public benchmark snapshot](https://github.com/itsloganmann/quantum-agent-bench-public/blob/7cd896ab21a1211fffdf08f3027a9ef021c1e4c3/data/audits/codex-52-task-effort-scores.csv). Its 52 task versions use different rubrics and include a physical readout comparison on archived IQM Garnet measurements.

## Citation

Mann, L., & Reddy, P. (2026). *Quantum Agent Bench: Diagnosis and Repair under Simulated Hardware Drift* (Version 2). Zenodo. [10.5281/zenodo.25131643](https://doi.org/10.5281/zenodo.25131643)

[December 8 correction and paired pilot data](../2026-12-08-correction/) · [November 30 preprint](https://doi.org/10.5281/zenodo.24766459)

Copyright retained by the authors. The paper is available for reading and citation. The software license in this repository applies to the software described in [NOTICE](../../NOTICE).

PDF SHA-256 `3b6708cc49dff7e01dd6f38c1b6d3ae7f7a03845950eb7b5e5b39be1da810592`
