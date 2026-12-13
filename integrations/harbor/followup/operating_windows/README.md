# Simulated control pulses and readout under variable operating conditions

Each task has eight operating windows. The agent sees separate calibration observations, several candidate policies, and a short, separately sampled rehearsal for each policy. It chooses one policy per window. The verifier tests that choice on independent simulations. Every window has equal weight.

- **Control pulses.** The agent picks a correction on the three axes of a simulated qubit drive. The score is the fraction of newly simulated gates with fidelity of at least 0.993 to the intended X gate. The single-qubit unitary fidelity follows [Nielsen, Eqs. (3) and (17)](https://arxiv.org/abs/quant-ph/0205035). Independent matrix simulation checks the implemented formula. Random drive variations leave some gates below the fidelity threshold even with a good correction.
- **Readout.** The agent picks a linear rule for assigning a prepared qubit state from its two measurement coordinates, I and Q. The score is the fraction of labels assigned correctly, weighting the two preparations equally. The simulator uses overlapping Gaussian distributions. New windows vary their rotation, offset and covariance.

The known method compares pulse corrections at the measured mean drive and scores readout rules against Gaussian fits to the labeled calibration. The nominal baseline keeps the old setting. On the changed windows, the known method must reduce the nominal failure rate by at least 20% relative during qualification. The best observed policy uses the independent test outcomes for retrospective comparison. Its score helps separate operating variability from points lost through the submitted choice.

These measurements reflect simulated operating conditions and the supplied policy options. The tasks and metrics changed relative to their earlier versions.

## Matched Codex models

Eight subscription-backed Codex models completed the same 18 sealed operating-window v2 tasks at high reasoning effort, seven control-pulse tasks and eleven readout tasks. The overall mean weights each task equally. The table covers 144 scored rollouts.

| Model ID | Control pulses | Readout | Overall | Scored tasks |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.2-astra` | 69.30% | 75.07% | 72.83% | 18/18 |
| `gpt-6.2-sol` | 69.32% | 75.02% | 72.80% | 18/18 |
| `gpt-6.1-terra` | 69.22% | 74.83% | 72.65% | 18/18 |
| `gpt-6.1-sol` | 69.30% | 74.98% | 72.77% | 18/18 |
| `gpt-6-astra` | 69.24% | 75.00% | 72.76% | 18/18 |
| `gpt-6-sol` | 69.30% | 74.90% | 72.72% | 18/18 |
| `gpt-6-luna` | 69.26% | 74.89% | 72.70% | 18/18 |
| `gpt-5.6-luna` | 58.98% | 74.68% | 68.57% | 18/18 |

Five Terra responses and eleven GPT-6.1 Sol responses used commands in the initial no-tool runs. Those attempts were unscored. The replacement attempts used the same inputs with the shell tool disabled. Every grade in the table was reproduced with the pinned grader against the exact submitted answer. The earlier Astra and Sol results retain their original task version and scoring.

## GPT-6.3 Astra coverage

GPT-6.3 Astra completed all 18 simulated operating-window tasks at High effort. Each grade was replayed against the same frozen eight windows and grader used by the original cohort. Each task contributes equally to the overall mean.

| Model ID | Control pulses | Readout | Overall | Scored tasks |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.3-astra` | 69.24% | 75.00% | 72.76% | 18/18 |
| `gpt-6.2-astra` | 69.30% | 75.07% | 72.83% | 18/18 |
| `gpt-6.2-sol` | 69.32% | 75.02% | 72.80% | 18/18 |
| `gpt-6.1-terra` | 69.22% | 74.83% | 72.65% | 18/18 |
| `gpt-6.1-sol` | 69.30% | 74.98% | 72.77% | 18/18 |
| `gpt-6-astra` | 69.24% | 75.00% | 72.76% | 18/18 |
| `gpt-6-sol` | 69.30% | 74.90% | 72.72% | 18/18 |
| `gpt-6-luna` | 69.26% | 74.89% | 72.70% | 18/18 |
| `gpt-5.6-luna` | 58.98% | 74.68% | 68.57% | 18/18 |

| GPT-6.3 Astra task | Score |
| --- | ---: |
| Control pulses 04 | 69.42% |
| Control pulses 05 | 68.40% |
| Control pulses 07 | 70.21% |
| Control pulses 10 | 69.31% |
| Control pulses 11 | 70.35% |
| Control pulses 12 | 69.65% |
| Control pulses 13 | 67.36% |
| Readout 01 | 75.13% |
| Readout 02 | 74.97% |
| Readout 04 | 74.73% |
| Readout 05 | 75.19% |
| Readout 06 | 74.69% |
| Readout 08 | 75.09% |
| Readout 10 | 75.41% |
| Readout 11 | 75.23% |
| Readout 12 | 74.82% |
| Readout 14 | 75.33% |
| Readout 15 | 74.43% |

For the final nine runs, the review linked 72 of 72 point-losing checks to the final policy choices. There was one rollout per model, task and effort on this fixed simulator cohort.

### Comparison with keeping the previous setting

We scored GPT-6.3 Astra’s submitted choices, the unchanged setting, and the best supplied option on the same grading windows. The last column selects each window’s best option after observing the grading outcomes. It is a retrospective ceiling for the supplied options.

| Simulated task group | Windows | GPT-6.3 Astra High | Unchanged setting | Best supplied option in hindsight |
| --- | ---: | ---: | ---: | ---: |
| Control pulses | 56 | 69.24% | 20.35% | 69.52% |
| Readout | 88 | 75.00% | 53.97% | 75.29% |
| All tasks | 144 | 72.76% | 40.90% | 73.05% |

The submitted choices improved on the unchanged setting in 119 windows, tied in 23 and scored lower in 2. They matched the best observed option in 114 windows. The remaining 30 choices cost 0.28 percentage points overall.

These are fixed simulator windows and a bounded set of options. Each task has eight equally weighted windows and one rollout. The comparison applies to the scores on these fixed simulated windows.

## Medium and High on the same windows

GPT-6.3 Astra averaged 72.78% at Medium and 72.76% at High across 18 simulated tasks, weighting each task equally. The two efforts matched in 56 of 56 windows across seven pulse tasks (69.24% at both efforts). On 11 readout tasks they matched in 82 of 88 windows. Medium scored 75.03% and High scored 75.00%.

For each listed task we compared one GPT-6.3 Astra submission at each effort on the same eight simulated windows. Both chose among the same five options per window. We replayed the original grader on the archived choices. Counts refer to successful operations or correct state assignments. The match column counts identical choices, even when several options earn similar scores.

### Control pulses at two efforts

Each task covers 65,536 simulated operations. The fixed rule uses the measured mean drive.

| Task | Medium correct | Medium score | High correct | Matches | Fixed rule | Best in hindsight |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Control pulses 04 | 45,492 | 69.42% | 45,492 | 8/8 | 45,492 | 45,578 |
| Control pulses 05 | 44,824 | 68.40% | 44,824 | 8/8 | 44,824 | 45,360 |
| Control pulses 07 | 46,013 | 70.21% | 46,013 | 8/8 | 45,504 | 46,120 |
| Control pulses 10 | 45,421 | 69.31% | 45,421 | 8/8 | 45,665 | 45,665 |
| Control pulses 11 | 46,103 | 70.35% | 46,103 | 8/8 | 46,103 | 46,358 |
| Control pulses 12 | 45,646 | 69.65% | 45,646 | 8/8 | 45,646 | 45,646 |
| Control pulses 13 | 44,146 | 67.36% | 44,146 | 8/8 | 44,146 | 44,180 |

Medium matched the fixed rule in 53 of 56 windows. Where their choices differed, Medium gained 616 and lost 351 correct operations relative to the rule. Choosing the best option in each window after seeing the test outcomes would have yielded 1,262 more successful operations than Medium.

On Control pulses 07 the two efforts made the same choices. Relative to the measured-mean rule, one choice gained 616 successes and another lost 107. The net gain of 509 more than offset the 244 lost on Task 10. Across all seven pulse tasks, both efforts finished 265 operations ahead of the rule on 458,752 trials.

### Readout at two efforts

Each task covers 131,072 simulated assignments. The fixed rule uses Gaussian fits to the labeled calibration data.

| Task | Medium correct | Medium score | High correct | Matches | Fixed rule | Best in hindsight |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Readout 01 | 98,514 | 75.16% | 98,470 | 5/8 | 98,514 | 98,660 |
| Readout 02 | 98,092 | 74.84% | 98,267 | 7/8 | 98,056 | 98,585 |
| Readout 04 | 98,257 | 74.96% | 97,956 | 7/8 | 98,257 | 98,286 |
| Readout 05 | 98,550 | 75.19% | 98,550 | 8/8 | 98,550 | 98,932 |
| Readout 06 | 97,895 | 74.69% | 97,895 | 8/8 | 97,748 | 98,500 |
| Readout 08 | 98,635 | 75.25% | 98,422 | 7/8 | 98,562 | 99,369 |
| Readout 10 | 98,845 | 75.41% | 98,845 | 8/8 | 98,914 | 98,914 |
| Readout 11 | 98,611 | 75.23% | 98,611 | 8/8 | 98,611 | 98,728 |
| Readout 12 | 98,073 | 74.82% | 98,073 | 8/8 | 98,073 | 98,920 |
| Readout 14 | 98,738 | 75.33% | 98,738 | 8/8 | 98,300 | 99,062 |
| Readout 15 | 97,555 | 74.43% | 97,555 | 8/8 | 97,339 | 97,622 |

Medium matched the fixed rule in 80 of 88 windows. Where their choices differed, Medium gained 1,228 and lost 387 correct assignments relative to the rule. Choosing the best option in each window after seeing the test outcomes would have yielded 3,813 more correct assignments than Medium.

Medium made 383 more correct assignments than High out of 1,441,792. Across the six windows where choices differed, Medium did better in four and High did better in two. Medium got 175 fewer assignments right than High on Readout 02 and 301 more on Readout 04. On Readout 06 both chose identically and finished 147 assignments ahead of the fixed rule, gaining 465 and losing 318 across windows.

### What the comparison measures

The hindsight column sums the best observed count in each window. It uses information unavailable at decision time. On Control pulses 05, both efforts and the rule left 536 successes available. The gap isolates losses that a different selection could have avoided on these draws. It cannot tell us which alternative would win on a fresh draw. The choices alone cannot identify the reasoning behind them. A single submission at each effort cannot establish a typical effect of reasoning effort.

[Full score matrix](../../../../data/audits/codex-52-task-effort-scores.csv)

## Matched reasoning efforts

GPT-6.2 Astra and Sol each completed 18 new medium-effort rollouts on the same task versions and inputs used at high effort. All 36 new grades replayed with the same scorer. Each task has equal weight.

| Model ID | Medium control pulses | Medium readout | Medium overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.2-astra` | 69.16% | 75.01% | 72.74% | 72.83% |
| `gpt-6.2-sol` | 69.24% | 75.03% | 72.78% | 72.80% |

The observed mean differences were 0.09 percentage points for Astra and 0.02 points for Sol at medium versus high effort.

Both models also completed all 18 low-effort grades with the same inputs and scorer. All 36 low-effort grades and their per-window trajectory reviews replayed from the submitted answers.

| Model ID | Low control pulses | Low readout | Low overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.2-astra` | 69.15% | 75.00% | 72.73% | 72.83% |
| `gpt-6.2-sol` | 69.19% | 74.97% | 72.72% | 72.80% |

The low-to-high mean differences were 0.10 percentage points for Astra and 0.08 points for Sol. The comparison uses one rollout per task, model and effort setting on these 18 inputs. It measures choices among the supplied policies in these simulations.

At ultra effort, all 36 grades also replayed on the same 18 tasks.

| Model ID | Ultra control pulses | Ultra readout | Ultra overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.2-astra` | 69.15% | 75.00% | 72.73% | 72.83% |
| `gpt-6.2-sol` | 69.30% | 75.03% | 72.80% | 72.80% |

Astra's ultra mean was 0.10 percentage points below its high-effort mean. Sol's mean differed by less than 0.01 percentage points.

At extra-high effort (`xhigh`), all 36 grades replayed on the same inputs and scorer.

| Model ID | Extra-high control pulses | Extra-high readout | Extra-high overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.2-astra` | 69.30% | 75.03% | 72.80% | 72.83% |
| `gpt-6.2-sol` | 69.24% | 75.01% | 72.77% | 72.80% |

Both models scored 0.03 percentage points below their high-effort means.

At max effort, all 36 grades replayed on the same inputs and scorer.

| Model ID | Max control pulses | Max readout | Max overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.2-astra` | 69.30% | 75.09% | 72.84% | 72.83% |
| `gpt-6.2-sol` | 69.24% | 75.05% | 72.79% | 72.80% |

Both max-effort means differed from their high-effort means by less than 0.02 percentage points.

## GPT-6.1 Terra and Sol at medium effort

All 36 new grades replayed on the same 18 operating-window cases and graders used at high effort.

| Model ID | Medium control pulses | Medium readout | Medium overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.1-terra` | 69.22% | 74.87% | 72.67% | 72.65% |
| `gpt-6.1-sol` | 69.24% | 74.95% | 72.73% | 72.77% |

### GPT-6.1 Terra and Sol at low effort

All 36 low-effort grades replayed on the same 18 operating-window v2 tasks and pinned grader. Each model ran seven control-pulse and eleven readout tasks. The overall means weight each task equally.

| Model ID | Low control pulses | Low readout | Low overall | Matched medium overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: | ---: |
| `gpt-6.1-terra` | 68.97% | 74.85% | 72.56% | 72.67% | 72.65% |
| `gpt-6.1-sol` | 69.30% | 74.87% | 72.71% | 72.73% | 72.77% |

The low-effort means were within 0.11 percentage points of both matched settings for each model. This comparison covers these 18 simulated tasks and one rollout per model, task and effort.

### GPT-6.1 Terra and Sol at extra-high effort

All 36 extra-high grades replayed on the same 18 operating-window v2 tasks and pinned grader. Each model ran seven control-pulse and eleven readout tasks.

| Model ID | Extra-high control pulses | Extra-high readout | Extra-high overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.1-terra` | 69.12% | 74.95% | 72.68% | 72.65% |
| `gpt-6.1-sol` | 69.24% | 75.01% | 72.77% | 72.77% |

Across low, medium, high and extra-high effort, each model's overall means span less than 0.13 percentage points on this cohort. Each task contributes equally to the overall mean. There is one rollout per model, task and effort.

### GPT-6 Astra and Sol at medium effort

All 36 medium-effort grades replayed on the same 18 operating-window v2 tasks and scorer. Each model ran seven control-pulse and eleven readout tasks.

| Model ID | Medium control pulses | Medium readout | Medium overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6-astra` | 69.24% | 74.96% | 72.74% | 72.76% |
| `gpt-6-sol` | 69.11% | 74.87% | 72.63% | 72.72% |

For each model the mean differs from its matched high-effort result by less than 0.09 percentage points. Each of these 18 simulated tasks contributes equally to the mean, with one rollout per model and effort.

### GPT-6 Astra and Sol at max effort

All 36 max-effort grades replayed on the same 18 operating-window v2 tasks and scorer. Each model ran seven control-pulse and eleven readout tasks.

| Model ID | Max control pulses | Max readout | Max overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6-astra` | 69.24% | 75.00% | 72.76% | 72.76% |
| `gpt-6-sol` | 59.47% | 74.94% | 68.92% | 72.72% |

One GPT-6 Sol submission on Control pulses 05 returned malformed JSON and earned 0.00% across eight windows. Its grade is included in the mean. Each task contributes equally, with one rollout per model, task and effort.

### GPT-6 Astra and Sol at low effort

All 36 low-effort grades replayed on the same 18 operating-window v2 tasks and scorer. Each model ran seven control-pulse and eleven readout tasks.

| Model ID | Low control pulses | Low readout | Low overall |
| --- | ---: | ---: | ---: |
| `gpt-6-astra` | 69.24% | 74.93% | 72.72% |
| `gpt-6-sol` | 68.91% | 74.55% | 72.35% |

Each task contributes equally, with one rollout per model, task and effort.

### GPT-6 Astra and Sol at extra-high effort

All 36 extra-high-effort grades replayed on the same 18 operating-window v2 tasks and scorer. Each model ran seven control-pulse and eleven readout tasks.

| Model ID | Extra-high control pulses | Extra-high readout | Extra-high overall |
| --- | ---: | ---: | ---: |
| `gpt-6-astra` | 69.24% | 75.02% | 72.78% |
| `gpt-6-sol` | 69.11% | 74.88% | 72.64% |

Each task contributes equally, with one rollout per model, task and effort.

### GPT-6 Astra and Sol at ultra effort

All 36 ultra-effort grades replayed on the same 18 simulated operating-window v2 tasks and pinned scorer. Each model ran seven control-pulse and eleven readout tasks.

| Model ID | Ultra control pulses | Ultra readout | Ultra overall |
| --- | ---: | ---: | ---: |
| `gpt-6-astra` | 69.24% | 74.97% | 72.74% |
| `gpt-6-sol` | 69.24% | 75.00% | 72.76% |

Each task contributes equally, with one eligible rollout per model, task and effort. Six initial attempts with tool activity were excluded. Their exact-input replays supply the six corresponding grades.

### GPT-6.1 Terra and Sol at max effort

All 36 max-effort grades replayed on the same 18 operating-window v2 tasks and pinned grader. Each model ran seven control-pulse tasks and eleven readout tasks.

| Model ID | Max control pulses | Max readout | Max overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.1-terra` | 69.24% | 75.00% | 72.76% | 72.65% |
| `gpt-6.1-sol` | 69.24% | 75.03% | 72.78% | 72.77% |

Each task contributes equally to the mean, with one rollout per model, task and effort.

### GPT-6.1 Terra and Sol at ultra effort

All 36 ultra-effort grades replayed on the same 18 operating-window v2 tasks and pinned grader. Each model ran seven control-pulse tasks and eleven readout tasks.

| Model ID | Ultra control pulses | Ultra readout | Ultra overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6.1-terra` | 69.26% | 74.98% | 72.76% | 72.65% |
| `gpt-6.1-sol` | 69.24% | 75.00% | 72.76% | 72.77% |

Each task contributes equally to the mean, with one rollout per model, task and effort. Terra and Sol now have all six matched reasoning settings on these tasks. Both models round to the same ultra-effort mean at two decimal places.

### GPT-6 Luna and GPT-5.6 Luna at max effort

All 36 grades independently replayed on the same 18 sealed operating-window v2 tasks and pinned grader. Each model completed seven simulated control-pulse tasks and eleven simulated readout tasks.

| Model ID | Max control pulses | Max readout | Max overall | Matched high overall |
| --- | ---: | ---: | ---: | ---: |
| `gpt-6-luna` | 69.11% | 74.95% | 72.68% | 72.70% |
| `gpt-5.6-luna` | 69.04% | 74.88% | 72.61% | 68.57% |

The overall mean weights each task equally, with one eligible rollout per model, task and effort. The rollout review linked all 288 scoring checks that lost credit to final submitted choices.

### GPT-6 Luna and GPT-5.6 Luna at medium effort

All 36 grades independently replayed on the same 18 frozen operating-window v2 tasks and grader used at max effort. Each model completed seven simulated control-pulse tasks and eleven simulated readout tasks.

| Model ID | Control pulses | Readout | Overall |
| --- | ---: | ---: | ---: |
| `gpt-6-luna` | 65.53% | 73.22% | 70.23% |
| `gpt-5.6-luna` | 68.74% | 74.27% | 72.12% |

Each task has equal weight in the overall mean. Each model completed one rollout per task at this effort. The review linked all 288 grading deductions to final choices.

### GPT-6 Luna and GPT-5.6 Luna at extra-high effort

All 36 grades replayed against the same frozen operating-window v2 tasks and grader. Each model completed seven simulated control-pulse tasks and eleven simulated readout tasks.

| Model ID | Control pulses | Readout | Overall |
| --- | ---: | ---: | ---: |
| `gpt-6-luna` | 69.29% | 74.98% | 72.77% |
| `gpt-5.6-luna` | 68.88% | 74.69% | 72.43% |

The overall mean gives each task equal weight. Each model completed one rollout per task at this effort. The review linked all 288 grading deductions to final submitted choices.

### GPT-6 Luna and GPT-5.6 Luna at low effort

All 36 grades replayed on the same frozen operating-window v2 tasks and grader. Each model completed seven simulated control-pulse tasks and eleven simulated readout tasks.

| Model ID | Control pulses | Readout | Overall |
| --- | ---: | ---: | ---: |
| `gpt-6-luna` | 67.58% | 73.21% | 71.02% |
| `gpt-5.6-luna` | 68.40% | 73.90% | 71.76% |

The overall mean gives each task equal weight. Each model completed one rollout per task at this effort. The review linked all 288 grading deductions to final submitted choices.

## Separate mixed-device pulse comparison

The two mixed-device v3 control-pulse tasks each ask the agent to diagnose and calibrate two simulated devices. They use a different rubric from the operating-window tasks above. The following matched comparisons use GPT-6.2 Astra and Sol. Four medium-effort grades replayed on the same held-out inputs and scorer as their high-effort counterparts.

| Task | Astra medium | Astra high | Sol medium | Sol high |
| --- | ---: | ---: | ---: | ---: |
| Control pulses 03 | 87.57% | 70.00% | 76.54% | 76.51% |
| Control pulses 06 | 66.54% | 64.40% | 15.57% | 70.00% |

Astra exceeded the 80% difficulty target at medium effort on Control pulses 03. On Control pulses 06, Sol's medium-effort answer missed the drive-compression check on both devices and recovered less of the available repair credit. Each row uses one rollout per model and effort. These grades describe the submitted choices on two tasks.

### Matched low effort on both mixed-device tasks

All four low-effort grades replayed on the same two-device inputs and grader as medium and high effort. Each row represents one rollout per model and effort.

| Task | Astra low | Astra medium | Astra high | Sol low | Sol medium | Sol high |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Control pulses 03 | 50.00% | 87.57% | 70.00% | 74.90% | 76.54% | 76.51% |
| Control pulses 06 | 18.33% | 66.54% | 64.40% | 66.54% | 15.57% | 70.00% |

### Matched extra-high effort on both mixed-device tasks

All four extra-high-effort grades and their failed checks replayed on the mixed-device v3 inputs and grader. Each score represents one rollout. The grades are separate from the 18-task operating-window comparison.

| Task | Astra extra-high | Sol extra-high |
| --- | ---: | ---: |
| Control pulses 03 | 79.95% | 70.00% |
| Control pulses 06 | 25.38% | 66.89% |

### Matched max effort on both mixed-device tasks

All four max-effort grades and their deductions replayed on the same held-out inputs and grader. Two earlier Astra attempts ran out of time before yielding a grade. The replacement attempts used the same task inputs, model and reasoning setting.

| Task | Astra max | Sol max |
| --- | ---: | ---: |
| Control pulses 03 | 84.27% | 72.71% |
| Control pulses 06 | 66.89% | 77.71% |

Astra exceeded the 80% difficulty target at max effort on Control pulses 03. Each score represents one graded rollout.

### Matched ultra effort on both mixed-device tasks

All four grades and eight linked failed checks replayed on the same two-device v3 inputs and pinned grader. Each score represents one rollout per model and task at ultra effort.

| Task | Astra ultra | Sol ultra |
| --- | ---: | ---: |
| Control pulses 03 | 84.34% | 84.29% |
| Control pulses 06 | 75.32% | 70.23% |

Both models exceeded the below-80% difficulty target on Control pulses 03. The two tasks now have results at all six reasoning settings for both models.

### GPT-6.3 Astra at High effort on mixed devices

Each row summarizes one rollout on two simulated devices. The grader gives diagnosis 40% of the score and repair 60%, then averages across devices. The totals use unrounded components.

| Task | Diagnosis | Repair | Total |
| --- | ---: | ---: | ---: |
| Control pulses 03 | 99.84% | 79.37% | 87.56% |
| Control pulses 06 | 86.32% | 63.02% | 72.34% |

Repair earned less credit than diagnosis on both tasks. Task 03 still exceeded the 80% difficulty target. Both scores use the frozen mixed-device v3 rubric.

## Original pulse tasks at High effort

GPT-6.3 Astra submitted one response per simulation. These two tasks use the original grading protocol. Each score combines 40% diagnosis and 60% repair, computed before rounding.

| Task | Diagnosis | Repair | Total |
| --- | ---: | ---: | ---: |
| Control pulses 01 | 0.00% | 37.09% | 22.26% |
| Control pulses 02 | 100.00% | 44.61% | 66.76% |

On Task 01 the model detected a change but missed one required diagnosis component, losing all diagnosis credit. On Task 02 it earned full diagnosis credit and less than half the available repair credit. The grader scores the submitted pulse separately from the diagnosis.

## Try a new set of windows in Harbor

Run these commands from the repository root with uv and Docker available.

```sh
umask 077
qab_example_dir=$(mktemp -d)
uv run python -c 'import secrets; print(secrets.token_hex(32))' > "$qab_example_dir/seed"
uv run --with numpy==2.5.4 python integrations/harbor/followup/operating_windows/export.py \
  --seed-file "$qab_example_dir/seed" --output "$qab_example_dir/tasks" \
  --task control-pulses-04 --task readout-01
uvx --from harbor==0.27.0 harbor run \
  -p "$qab_example_dir/tasks/readout-01-operating-windows-v2" -a oracle
```

The export creates two tasks. The command above checks readout. For pulse control, run this command in the same shell.

```sh
uvx --from harbor==0.27.0 harbor run -p "$qab_example_dir/tasks/control-pulses-04-operating-windows-v2" -a oracle
```

Both commands check packaging. The oracle copies the answer selected with hindsight from each window’s verification counts. It has access to outcomes a model never sees.

Keep the generated directory and seed private for scored runs. The agent container sees only the instruction and calibration observations. The verifier receives reference outcomes in a separate, offline container.
