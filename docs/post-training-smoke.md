# Small-model post-training check

We tested whether 24 adapter-training steps on simulated readout offset examples improved a small model's ability to detect a change. We used the same pinned Qwen3-0.6B checkpoint and greedy decoding before and after tuning. The two test sets were fresh offset examples and examples from a separate spread-change family. Each set had eight changed and eight unchanged cases. [Pinned Qwen checkpoint](https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca)

| Run | Fresh offsets, base → tuned | Separate spread changes, base → tuned |
| --- | ---: | ---: |
| RTX 4090, CUDA | 8/16 → 8/16 | 8/16 → 8/16 |
| Apple GPU, MPS | 8/16 → 8/16 | 8/16 → 8/16 |

The base model classified every example as changed. The tuned model classified every example as unchanged. Both strategies are at the 50% class-balance baseline. The experiment checked change detection. It did not measure the quality of a repair or produce an agent leaderboard result.

## External coding check

We separately evaluated the Apple GPU's base and tuned configurations on 12 tasks from a pinned Qiskit HumanEval Hard snapshot. Both used the same prompts, greedy decoding, thinking disabled and a 256-token output limit. Both scored **0/12**. All 24 replies failed the Python parsing gate, so we could not measure whether either version solved the underlying quantum programming problem. Twelve canonical reference solutions passed the same isolated grader. Twelve intentionally wrong submissions failed it. The small sample and output setting constrain the comparison. [Pinned Qiskit dataset](https://huggingface.co/datasets/Qiskit/qiskit_humaneval_hard/tree/961b6d4b7a109384e408d66f4accf200c04ec477)
