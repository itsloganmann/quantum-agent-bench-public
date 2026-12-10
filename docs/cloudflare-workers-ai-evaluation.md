# Cloudflare Workers AI evaluation

One GPT-OSS 120B rollout ran on each of the eight disclosed synthetic readout cases in the compact calibration-summary task. The prompt uses prepared-label counts, means and covariances. It rounds deployment I/Q values to five decimals and preserves shot order and batch membership. The same frozen offline rubric scored both the compact campus panel and this direct provider panel. [Public dataset v1](https://www.kaggle.com/datasets/loganmann24/quantum-agent-bench-synthetic-readout/versions/1) · [Readout grader and replay](readout-release.md)

| Exact provider model ID | Replayed grades | Valid submissions | Mean score |
| --- | ---: | ---: | ---: |
| `@cf/openai/gpt-oss-120b` | 8 / 8 | 7 / 8 | 31.31% |

The mean weights all eight cases equally and includes the zero for the invalid submission. Two offline scorer passes produced identical grades. The direct endpoint used its default reasoning setting and an 8,192-token output limit. Responses reported 2,640.97 neurons in total. [Provider model documentation](https://developers.cloudflare.com/workers-ai/models/gpt-oss-120b/) · [Provider usage terms](https://developers.cloudflare.com/workers-ai/platform/pricing/)

The previously recorded College IT GPT-OSS 120B endpoint averaged 59.38% on the same compact inputs. The two records use different endpoints, with one rollout per case for each endpoint. The scores describe this disclosed simulated readout panel. [College IT results](ucsb-college-it-evaluation.md#compact-input-version)
