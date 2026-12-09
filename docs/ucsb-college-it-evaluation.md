# UCSB College IT evaluation

Two models completed the same eight disclosed version 1 synthetic readout cases used in the fixed replay. The service used its default inference settings with an 8,192-token response limit. The scores use the pinned fixed-replay grader. The four unchanged and four changed cases had the same inputs for each model. [Public release and replay instructions](readout-release.md)

| UCSB College IT model ID | Scored cases | Mean score |
| --- | ---: | ---: |
| `gpt-oss-120b` | 8/8 | 34.72% |
| `gemma-4-26b-a4b-it` | 8/8 | 0.00% |
| `gemma-4-31b` | 0/4 attempted | Unscored |
| `gemma-4-26b-a4b-it-qat` | 0/4 attempted | Unscored |
| `qwen3.8-27b` | 0/4 attempted | Unscored |

The fixed public answer scored 50.00%. GPT-OSS 120B earned points on all four controls and zero on all four changed cases. On those four, three replies called the case unchanged and one supplied an invalid discriminator shape. All eight Gemma replies failed JSON validation. The three unscored models returned HTTP 499 on each attempted case. These results describe the disclosed synthetic batch.

## Compact input version

On the same eight disclosed cases, we replaced raw labeled calibration rows with counts, means and covariances for each prepared label. The deployment I/Q values were rounded to five decimals with the same shot order and batch membership. The scorer and output limit stayed the same. The new representation changes what the model sees, so its results have their own version.

| UCSB College IT model ID | Scored cases | Mean score |
| --- | ---: | ---: |
| `gpt-oss-120b` | 8/8 | 59.38% |
| `gemma-4-26b-a4b-it` | 8/8 | 0.00% |
| `gemma-4-31b` | 8/8 | 0.00% |
| `qwen3.8-27b` | 8/8 | 0.00% |
| `gemma-4-26b-a4b-it-qat` | 7/8 | Incomplete |

Both completed Gemma panels failed reply validation on all eight cases. Qwen failed reply validation on seven and failed the change check on the remaining case. The quantized Gemma endpoint returned HTTP 499 on one case after a sequential retry. The incomplete panel has no comparable mean.

## Public operating-window examples

We generated two new examples from the public operating-window task code, one for control pulses and one for readout. Each example has eight windows. Models used the same observations, options, scorer, and 2,048-token output limit. The table reports individual task scores. The examples are separate from the disclosed readout replay and the private 18-task operating-window scores. [Task contract and simulator](https://github.com/itsloganmann/quantum-agent-bench-public/tree/54f49d083e22b5a17661c487c76bdf4af80f44cd/integrations/harbor/followup/operating_windows)

| UCSB College IT model ID | Control pulses | Readout |
| --- | ---: | ---: |
| `gemma-4-26b-a4b-it` | 63.12% | 74.51% |
| `gemma-4-26b-a4b-it-qat` | 61.48% | 73.84% |
| `gemma-4-31b` | 66.21% | 74.52% |
| `gpt-oss-120b` | Unscored | 73.78% |
| `qwen3.8-27b` | 64.60% | 74.70% |

GPT-OSS 120B reached the output limit on the control-pulse example. Every generation endpoint in the verified catalog now has at least one score across the campus evaluations. The remaining incomplete panels retain their individual outcomes.

## Documentation retrieval check

We froze 12 queries and one intended source per query over eight public documentation excerpts at commit `bd3bfef9c5793ea33a7419dd333734c456fec8a0`. Each method ranked the same eight excerpts. Mean reciprocal rank averages one divided by the intended source's rank. Recall at 3 counts queries where that source appears among the first three. The reranking endpoint accepted the requested model alias and did not include a served model ID in its responses. This is a small documentation lookup check with task-specific labels.

| Method | Mean reciprocal rank | Intended source in top three |
| --- | ---: | ---: |
| Lexical overlap | 0.601 | 10/12 |
| `qwen3-embedding-8b`, cosine ranking | 0.806 | 12/12 |
| `bge-reranker` | 0.868 | 10/12 |
