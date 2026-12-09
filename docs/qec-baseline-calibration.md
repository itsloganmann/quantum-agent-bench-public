# Error-correction baseline and difficulty check

The existing 15-task executable decoder suite had at least one submission improve over nominal on every task. Across 165 rollouts, 124 improved, 13 tied, 18 worsened, and 10 lacked a measurable decoder result. The separately archived four-case Kaggle v2 pilot had zero repair-eligible cases. The results below are from a new structured development version with genuine repair opportunities. [Earlier pilot and correction](../paper/2026-12-08-correction/)

We tested matching inputs with GPT-6.2 Astra and GPT-6.2 Sol at high reasoning effort through the Codex subscription runner. Each model saw two unchanged controls, two diagnosis-only cases, and six repair cases. The measurement samples exposed to the agent, the samples used to qualify each repair opportunity, and the samples used to score it were independently drawn. Each final logical-error comparison paired the baseline and the proposed decoder on the same 300,000 simulated shots.

| Model | Development cases at full credit | Repair cases with fewer logical errors |
| --- | ---: | ---: |
| GPT-6.2 Astra, high | 10/10 | 6/6 |
| GPT-6.2 Sol, high | 10/10 | 6/6 |

In each repair case, the submitted adjustment reduced logical errors by 65 to 234 shots versus the unchanged decoder. These are difficulty calibration results outside the leaderboard. The perfect scores motivated a harder development version with simultaneous drift, fewer visible shots and a decoder that can already fit one change as the comparison.
