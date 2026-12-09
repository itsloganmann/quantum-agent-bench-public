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

## Documentation retrieval check

We froze 12 queries and one intended source per query over eight public documentation excerpts at commit `bd3bfef9c5793ea33a7419dd333734c456fec8a0`. Each method ranked the same eight excerpts. Mean reciprocal rank averages one divided by the intended source's rank. Recall at 3 counts queries where that source appears among the first three. The reranking endpoint accepted the requested model alias and did not include a served model ID in its responses. This is a small documentation lookup check with task-specific labels.

| Method | Mean reciprocal rank | Intended source in top three |
| --- | ---: | ---: |
| Lexical overlap | 0.601 | 10/12 |
| `qwen3-embedding-8b`, cosine ranking | 0.806 | 12/12 |
| `bge-reranker` | 0.868 | 10/12 |
