# AI Commons disclosed readout replay

On December 9, 2026, Claude Opus 5.5 scored **53.75%** across the eight disclosed synthetic readout cases in the [Kaggle version 1 dataset](https://www.kaggle.com/datasets/loganmann24/quantum-agent-bench-synthetic-readout/versions/1). The fixed public answer scores **50.00%** on the same cases. A model received the released observations and returned one JSON object with its discriminator and diagnosis. The [v0.3.0-1 replay grader](readout-release.md) evaluated the submitted discriminator against separate simulator measurements.

| Model | Cases with a score | Eight-case mean |
| --- | ---: | ---: |
| Claude Opus 5.5 | 8 / 8 | 53.75% |
| Claude Sonnet 5.5 | 3 / 8 | |
| GPT-6 Sol | 1 / 8 | |
| Kimi K3 | 1 / 8 | |
| Nemotron 3 Super 120B | 0 / 8 | |

AI Commons rejected the remaining requests after its quota was exhausted. This is a disclosed replay. The score is a rubric average across eight cases. Opus received full credit on all four unchanged controls. Two changed-case replies failed the JSON check, and two earned change-detection credit but no repair credit.

[Pinned grader and software](https://doi.org/10.5281/zenodo.24754604) · [Disclosed case index](https://www.kaggle.com/datasets/loganmann24/quantum-agent-bench-synthetic-readout/versions/1)
