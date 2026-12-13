# Eight decisions in a quantum calibration test

[Read the field note](https://quantum-agent-bench.pages.dev/notes/eight-decisions/) · [Task 12](#task-12) · [Task 10](#task-10) · [Task 11](#task-11) · [All nine models](#model-scores)

Each task gives the agent eight chances to adjust a simulated qubit drive. Each time, the agent sees calibration measurements and a rehearsal of five options. It can keep the current setting or choose one of four corrections. All five face the same 8,192 fresh trials per window. The agent earns credit for its choice.

## Task 12

**Phase and detuning. Could a different choice have prevented any of the 19,890 misses?**

No. GPT-6.2 Astra and GPT-6.2 Sol each got 45,646 of 65,536 operations right (69.65%). The engineering rule and the best available settings in hindsight also reached 45,646. Holding the original setting throughout gave only 12,740 successes (19.44%).

The agents improved on doing nothing. The remaining 65,536 − 45,646 = **19,890 misses** persisted even with hindsight. A different pulse design might help, but the agent could only choose among the settings provided.

[Compare the three tasks](#reference-scores) · [Raw Task 12 record (JSON)](https://github.com/itsloganmann/quantum-agent-bench-public/blob/5423ea627f075cc333e5396f9099bcd2600dd071/data/audits/benchmark-operating-windows-51.json#L185-L203)

## Task 10

**Angle and phase. Could an engineer do better with the information the agent had?**

Yes. GPT-6.2 Astra and GPT-6.2 Sol each reached 45,421 successes (69.31%). The engineering rule reached 45,665 (69.68%), the best total available in hindsight. That recovers **244 operations** on this test.

All nine models fell short of the rule. The totals do not identify which individual choices to teach. That requires the submitted settings and a fresh comparison. The article’s interactive example uses a separate simulation.

[Compare the nine models](#model-scores) · [Raw Task 10 record (JSON)](https://github.com/itsloganmann/quantum-agent-bench-public/blob/5423ea627f075cc333e5396f9099bcd2600dd071/data/audits/benchmark-operating-windows-51.json#L147-L165)

## Task 11

**Angle and detuning. Should we always copy the engineering rule?**

Here GPT-6.2 Astra and GPT-6.2 Sol each reached 46,358 successes (70.74%). The rule reached 46,103 (70.35%). Copying the rule on every window would have cost each agent **255 successes**. Both agents matched the best total available in hindsight.

This reversal is why the three examples are useful together. We chose them after seeing the scores. They cannot establish which method will win on a new device.

[Compare the three tasks](#reference-scores) · [Raw Task 11 record (JSON)](https://github.com/itsloganmann/quantum-agent-bench-public/blob/5423ea627f075cc333e5396f9099bcd2600dd071/data/audits/benchmark-operating-windows-51.json#L166-L184)

## Reference scores

Successful operations out of 65,536 per task. Each count is the unrounded score multiplied by 8 × 8,192. The score is the fraction of operations that cleared the threshold.

| Method | Task 12 | Task 10 | Task 11 |
| --- | ---: | ---: | ---: |
| Keep the original setting | 12,740 | 14,405 | 13,451 |
| Engineering rule | 45,646 | 45,665 | 46,103 |
| Best with hindsight | 45,646 | 45,665 | 46,358 |

The engineering rule picks the setting with the highest predicted fidelity at the measured mean error. The hindsight row picks the largest observed test count separately for each window. Only the latter can see the test outcomes before choosing.

[Reference calculation](https://github.com/itsloganmann/quantum-agent-bench-public/blob/5423ea627f075cc333e5396f9099bcd2600dd071/integrations/harbor/followup/operating_windows/fixtures.py#L249-L268) · [Reference records (JSON)](https://github.com/itsloganmann/quantum-agent-bench-public/blob/5423ea627f075cc333e5396f9099bcd2600dd071/data/audits/benchmark-operating-windows-51.json#L147-L203)

## Model scores

Successful operations out of 65,536 at high reasoning effort. Each entry is one verified rollout on the fixed set of windows.

| Model | Task 12 | Task 10 | Task 11 |
| --- | ---: | ---: | ---: |
| GPT-6.3 Astra | 45,646 | 45,421 | 46,103 |
| GPT-6.2 Astra | 45,646 | 45,421 | 46,358 |
| GPT-6.2 Sol | 45,646 | 45,421 | 46,358 |
| GPT-6.1 Terra | 45,646 | 45,421 | 46,015 |
| GPT-6.1 Sol | 45,646 | 45,421 | 46,358 |
| GPT-6 Astra | 45,646 | 45,421 | 46,103 |
| GPT-6 Sol | 45,646 | 45,421 | 46,358 |
| GPT-6 Luna | 45,646 | 45,421 | 46,062 |
| GPT-5.6 Luna | 45,646 | 44,228 | 46,015 |

To check the [underlying scores (CSV)](https://github.com/itsloganmann/quantum-agent-bench-public/blob/5423ea627f075cc333e5396f9099bcd2600dd071/data/audits/codex-52-task-effort-scores.csv), select Control pulses 10, 11 and 12 with task version `operating-windows-v2`, effort `high` and state `verified`. For the JSON records, use `scores` and `reference_scores`. The field `previous_scores` describes an earlier version.

[Task design and fidelity definition](https://github.com/itsloganmann/quantum-agent-bench-public/blob/5423ea627f075cc333e5396f9099bcd2600dd071/integrations/harbor/followup/operating_windows/README.md) · [Pulse conditions](https://github.com/itsloganmann/quantum-agent-bench-public/blob/5423ea627f075cc333e5396f9099bcd2600dd071/integrations/harbor/followup/operating_windows/fixtures.py#L10-L29) · [Simulation](https://github.com/itsloganmann/quantum-agent-bench-public/blob/5423ea627f075cc333e5396f9099bcd2600dd071/integrations/harbor/followup/operating_windows/fixtures.py#L81-L135) · [Grader](https://github.com/itsloganmann/quantum-agent-bench-public/blob/5423ea627f075cc333e5396f9099bcd2600dd071/integrations/harbor/followup/operating_windows/score.py#L16-L58)

## Medium effort

GPT-6.3 Astra made the same 24 choices at Medium and High effort. On each task, the two submissions faced the same eight simulated windows, with 8,192 operations per window and 65,536 per task. The last column gives the best count obtainable by choosing among the five settings after seeing the outcomes.

| Task | Medium successes | Medium score | High successes | Matching choices | Engineering rule | Best in hindsight |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 45,421 | 69.31% | 45,421 | 8/8 | 45,665 | 45,665 |
| 11 | 46,103 | 70.35% | 46,103 | 8/8 | 46,103 | 46,358 |
| 12 | 45,646 | 69.65% | 45,646 | 8/8 | 45,646 | 45,646 |

On Task 10 the engineering rule recovered 244 operations over either submission. On Tasks 11 and 12 it made the same choices as both submissions. The difference between those ties matters. On Task 11 another available choice could have recovered 255 operations in hindsight. On Task 12 no available choice could have improved the count. A single submission per effort cannot establish what a change in reasoning effort usually does.

[Compare the full score matrix](../data/audits/codex-52-task-effort-scores.csv)
