# Changes in repair quality across effort levels

[All decoder studies](qec-baseline-calibration.md) · [Tool limits](qec-tool-budget.md)

## Which repairs changed between Low and High effort?

GPT-6.3 Astra passed **9 of 11** changed-condition tasks at each effort. Both reports identified the simulated condition exactly on all 11. The same number of passes hid two different outcomes.

| Repair result | Tasks | Count |
| --- | --- | ---: |
| Both passed | 04, 05, 06, 07, 08, 11, 12, 14 | 8 |
| Only Low passed | 13 | 1 |
| Only High passed | 15 | 1 |
| Neither passed | 09 | 1 |

Each pair used the same task version and 300,000 simulated grading shots. Task 08 kept its restricted runtime. Task 10 Low was unscored, so the comparison covers 11 of 12 changed conditions. Both efforts passed all three stationary controls separately. Low made fewer logical errors on two changed tasks, tied on three and made more on six. These are single attempts on shared cases.

### Task 15 on the same shots

Both submissions identified the moving gate fault and all 20 affected sites. High made 308 logical errors and passed both repair checks. Low made 414 and exceeded both limits (353 for absolute repair and 332 for relative repair). The scores of 59.58% and 45.67% measure the reduction from ordinary matching.

The last two columns show how Low changed errors relative to each row in an isolated replay.

| Comparison | Errors | Fixed by Low | Introduced by Low |
| --- | ---: | ---: | ---: |
| Ordinary matching | 762 | 510 | 162 |
| Nominal correlated matching | 401 | 18 | 31 |
| Adaptive correlated matching | 309 | 48 | 153 |
| GPT-6.3 Astra High | 308 | 48 | 154 |

High corrected 28 errors from adaptive matching and introduced 27. Its one-error advantage is specific to this simulated batch.

An equal score can also hide different mistakes. [GPT-6.2 Sol Max](qec-moving.md#sol-at-max-effort-on-original-error-correction-15) also made 414 errors. Against the same nominal correlated predictions, Sol fixed 17 errors and introduced 30. Low fixed 18 and introduced 31.

Both Astra submissions contained an optional compiled refinement. It was unavailable in the replay sandbox. For each effort, forcing portable matching reproduced every prediction from the unmodified replay. The original High receipt recorded an error count without a prediction digest, so the paired counts describe the reconstructed outputs. The replay adds no model grades or hardware evidence.

## How did Medium compare on Task 15?

**GPT-6.3 Astra Medium identified the simulated fault correctly but missed both repair targets.** Its decoder made 435 errors on 300,000 shots. That is a **42.91%** reduction from ordinary matching, which made 762 errors. Offline adaptive matching made 309.

| Comparison decoder | Errors | Errors Medium fixed | Errors Medium introduced | Net errors prevented |
| --- | ---: | ---: | ---: | ---: |
| Ordinary matching | 762 | 513 | 186 | 327 |
| Correlated matching | 401 | 44 | 78 | -34 |
| Offline adaptive matching | 309 | 50 | 176 | -126 |
| Astra Low | 414 | 26 | 47 | -21 |
| Astra High | 308 | 49 | 176 | -127 |

Each comparison uses the same shots in the same order. Medium fixed 50 errors from adaptive matching and introduced 176. Two clean replays reproduced every prediction. A separate instrumented copy used the fallback path and returned the same bits. The original grade does not identify which path ran. This comparison covers one offline simulation.

## Did Medium change any predictions on Task 14?

**GPT-6.3 Astra Medium matched Low on all 300,000 simulated shots.** Each made 303 logical errors. High corrected one of those errors and introduced none. Medium scored **64.44%** because it prevented 549 of ordinary matching’s 852 errors on net.

| Comparison decoder | Errors | Errors Medium fixed | Errors Medium introduced | Net errors prevented |
| --- | ---: | ---: | ---: | ---: |
| Ordinary matching | 852 | 682 | 133 | 549 |
| Correlated matching | 458 | 217 | 62 | 155 |
| Offline adaptive matching | 298 | 21 | 26 | -5 |
| Astra Low | 303 | 0 | 0 | 0 |
| Astra High | 302 | 0 | 1 | -1 |

Medium correctly identified the moving gate fault and passed both repair checks. It still made five more errors than offline adaptive matching. Two clean replays reproduced every prediction. A separate copy that stopped if the optional compiled search loaded also finished with identical predictions. That check identifies the fallback in the instrumented copy only. These results describe one offline batch. They do not establish an advantage for a particular effort on new faults.

## How much did shot order matter on Task 14?

On the same 300,000 simulated shots, GPT-6.3 Astra at Low and High effort correctly reported the moving gate fault and all affected sites. Both repairs passed. High made 302 logical errors. Low agreed on all but one prediction and made 303 errors. Their scores of 64.55% and 64.44% measure the reduction from 852 errors with ordinary matching.

The choice of reference changes the conclusion. Low made 155 fewer errors than nominal correlated matching (458). Against adaptive matching (298), Low corrected 21 errors but introduced 26. The five extra errors describe this batch only.

We replayed the Low decoder with the same matching step and changed how it used surrounding observations to locate the fault. The last two columns compare the submitted decoder with each alternative.

| Observations used to infer the fault | Logical errors | Fixed by submission | Introduced by submission |
| --- | ---: | ---: | ---: |
| Current shot alone | 581 | 363 | 85 |
| Earlier and current shots | 309 | 9 | 3 |
| Full sequence (submitted) | 303 | 0 | 0 |

Most of the reduction from 581 to 303 errors was already present when the decoder used only earlier and current shots. The optional compiled path was unavailable during grading. Forcing the portable fallback reproduced all 300,000 predictions. These offline controls add no grades and measure no hardware latency.

## Which predictions changed at Medium effort on Task 13?

**Medium corrected 12 mistakes from Low and introduced nine.** The two GPT-6.3 Astra decoders agreed on 299,979 of the same 300,000 simulated shots. Medium made 1,173 errors and Low made 1,176. Ordinary matching made 1,972, so Medium recovered 40.52% of its errors on net.

| Comparison decoder | Errors | Errors Medium fixed | Errors Medium introduced | Net errors prevented |
| --- | ---: | ---: | ---: | ---: |
| Ordinary matching | 1,972 | 1,294 | 495 | 799 |
| Correlated matching | 1,502 | 614 | 285 | 329 |
| Offline adaptive matching | 1,313 | 319 | 179 | 140 |
| Astra Low | 1,176 | 12 | 9 | 3 |
| Astra High | 1,568 | 581 | 186 | 395 |

Medium correctly reported the moving gate fault and passed both repair checks. It used 28 of 40 tool calls. Two clean replays reproduced every prediction. A separate check that stopped execution if the optional compiled method loaded also finished with identical predictions. The fallback uses later shots to interpret earlier ones, so this comparison measures offline decoding. A three-error difference on one batch gives little evidence for choosing between Low and Medium on a new fault.

## What changed the repair on Task 13?

GPT-6.3 Astra correctly reported the moving fault, its mechanism and all affected sites at both Low and High effort. On the same 300,000 frozen simulated shots, Low passed both repair checks with **1,176 errors**. High missed both with **1,568**. The two submissions disagreed on 774 shots. Low fixed 583 errors and introduced 191 relative to High. This is one comparison between two submitted programs. It cannot establish a general effect of reasoning effort.

The grade measures the reduction in errors relative to ordinary matching (1,972 errors). Low scored 40.37% and High scored 20.49%. Against adaptive matching (1,313 errors), Low corrected 321 mistakes and introduced 184. Where all three references agreed, Low prevented eight net errors on 298,013 shots. On the other 1,987 shots it prevented 129. The third reference was nominal correlated matching (1,502 errors).

We varied two decisions in the Low program while keeping the matching method and shots fixed. The location list could stay as inferred from the visible deployment data or be revised from the unlabeled grading batch. The state estimate could use observations through the current shot or include later shots as well.

| Candidate fault locations | Forward state estimate | State estimate using both directions |
| --- | ---: | ---: |
| Fixed from deployment | 1,543 | 1,499 |
| Updated from the grading batch | 1,214 | 1,176 (submitted) |

Updating the list reduced errors by 329 with forward estimates and 323 with both directions. Including later shots reduced errors by 44 with a fixed list and 38 with an updated list. Only the second row met the 1,328-error recovery limit. Even its forward column uses the batch to select locations, so it does not establish live decoding performance.

The optional compiled search was unavailable in grading. Forcing the matching fallback reproduced every submitted prediction. These retrospective controls add no grades. The agent's separate development simulation is excluded.

## Did more effort change the decisions on Task 12?

**GPT-6.3 Astra made identical predictions on all 300,000 simulated shots at Low, Medium, High and Extra High.** All four submissions made 353 logical errors and scored 64.31% on the original simulation. The score measures the reduction from 989 errors with ordinary matching. We compared the predictions in shot order because equal totals alone can hide different mistakes.

| Reference | Errors | Errors each effort fixed | Errors each effort introduced | Net errors prevented |
| --- | ---: | ---: | ---: | ---: |
| Ordinary matching | 989 | 770 | 134 | 636 |
| Correlated matching | 560 | 267 | 60 | 207 |
| Offline adaptive matching | 361 | 25 | 17 | 8 |

Medium identified the moving fault and passed all five checks. It used 28 of 40 tool calls. Two clean replays reproduced every prediction. The submitted program included an optional compiled search. In a separate check, we made execution stop if that search loaded. The fallback completed and reproduced the same predictions. The original grade alone cannot tell us whether the compiled search ran.

Extra High identified the moving fault and passed all five checks. An independent replay confirmed the grade. In a separate diagnostic replay the program took its matching fallback. Forcing that fallback in a copy reproduced all 300,000 predictions. Only the unmodified program received a grade.

Each effort shared 336 errors with offline adaptive matching. On the 42 disagreements, each effort corrected 25 errors and introduced 17. That leaves eight fewer errors on this batch. The four settings share one simulation, so their agreement says little about performance on a new fault.

## How similar were the Task 11 decoders?

On the original prompt, GPT-6.3 Astra Low identified the moving fault and passed all five checks. Its decoder made **370 logical errors on 300,000 frozen simulated shots**. The 58.00% grade measures the reduction of 511 errors relative to ordinary matching. Adaptive matching made four fewer errors than Low.

| Comparison on the same shots | Errors | Errors Low corrected | Errors Low introduced | Net errors prevented by Low |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 881 | 659 | 148 | 511 |
| Nominal correlated matching | 509 | 204 | 65 | 139 |
| Adaptive correlated matching | 366 | 23 | 27 | −4 |
| GPT-6.3 Astra High | 369 | 0 | 1 | −1 |
| Low with forward state selection only | 372 | 7 | 5 | 2 |

**GPT-6.3 Astra Medium and High returned identical predictions on all 300,000 shots.** Medium identified the moving fault and passed all five checks. Its 369 logical errors give a score of 58.12% against ordinary matching. Compared with adaptive matching, it corrected 24 errors and introduced 27.

In the comparison before the Extra High run below, eight distinct decoder programs made exactly those same predictions. They were GPT-6.2 Astra at Medium, Extra-high, Max and Ultra, GPT-6.2 Sol at Medium and Max, and GPT-6.3 Astra at Medium and High. All 28 pairs agreed on every shot. GPT-6.3 Astra Low agreed with this group on 299,999 shots and missed the remaining one. Across the 21 graded submissions, two beat adaptive matching. Agreement here does not establish that the programs behave identically on new data.

The Low submission used a sequence of detector observations to infer the fault location before applying correlated matching. It selected cases for further search, but the optional compiled routine was unavailable in the grader. Forcing the matching fallback reproduced all 300,000 submitted predictions. Choosing the best state at each step without tracing back through later observations gave 372 errors. These retrospective controls add no grades. The separate simulation used by the agent during development did not supply the graded predictions.

### Extra High effort on Task 11

On the original prompt, GPT-6.3 Astra at Extra High identified the moving fault and passed all five checks. Independent replay confirmed **369 logical errors in 300,000 simulated trials**. The 58.12% score measures the reduction from 881 errors with ordinary matching. Medium, High and Extra High made the same predictions on every trial.

| Reference on the same trials | Reference errors | Errors Extra High corrected | Errors Extra High introduced | Net errors prevented by Extra High |
| --- | ---: | ---: | ---: | ---: |
| Ordinary nominal matching | 881 | 659 | 147 | 512 |
| Nominal correlated matching | 509 | 205 | 65 | 140 |
| Offline adaptive correlated matching | 366 | 24 | 27 | −3 |
| GPT-6.3 Astra Low | 370 | 1 | 0 | 1 |
| GPT-6.3 Astra Medium | 369 | 0 | 0 | 0 |
| GPT-6.3 Astra High | 369 | 0 | 0 | 0 |

Extra High and offline adaptive matching shared 342 errors. Of the 51 trials on which they disagreed, Extra High was correct on 24 and the reference on 27. The reference therefore made three fewer errors on this batch.

A diagnostic copy entered the matching fallback when the optional compiled routine was unavailable. Forcing that fallback in a separate copy reproduced all 300,000 predictions. Only the unmodified submission received a grade.

## Did tied decoders make the same mistakes on Task 10?

In the comparison before the Extra High run below, eight of the 20 graded submissions on the original prompt formed eight pairs with equal logical error counts. We checked their binary predictions on the same 300,000 frozen simulated shots.

| Submissions | Errors each | Shots with different predictions per pair | Errors shared per pair |
|---|---:|---:|---:|
| GPT-6.2 Astra Low and Max | 1,424 | 2 | 1,423 |
| GPT-6.2 Astra Extra-high and Ultra, GPT-6.3 Astra High | 1,425 | 0 in all three pairs | 1,425 |
| GPT-6.3 Astra Medium vs each of the three submissions above | 1,425 | 2 in each of three pairs | 1,424 |
| GPT-6.2 Astra Medium and GPT-6.2 Sol Low | 1,430 | 40 | 1,410 |

In the last row, each submission was right on 20 of the 40 disagreements. The three decoders in the second row agreed on every shot. They each fixed 141 adaptive matching errors and introduced 92. [GPT-6.3 Astra Medium](qec-baseline-calibration.md#where-did-the-tied-decoders-differ-on-task-10) fixed 140 and introduced 91. Its two disagreements with each of those three decoders split evenly, one error fixed and one introduced. Matching on this sample does not establish that the implementations are equivalent on new data.

**Separate unscored attempt.** GPT-6.3 Astra Low reported the moving fault correctly. Its decoder tried to launch a C++ compiler during grading. The sandbox denied the request, and the decoder had no fallback. The original instructions omitted this restriction. Replaying the unmodified submission reproduced the failure before any logical predictions were returned. The matrix leaves this score blank and excludes the attempt from averages. The agent's separate development simulation cannot supply a held-out score.

### Extra High effort on Task 10

On the original simulated Task 10, GPT-6.3 Astra at Extra High identified the moving fault and passed both repair checks. It made **1,427 logical errors in 300,000 trials**, a **47.61% reduction from ordinary matching**. It made 47 fewer errors than offline adaptive matching and two more than either Medium or High.

| Reference | Reference errors | Errors Extra High fixed | New errors | Net errors prevented |
|---|---:|---:|---:|---:|
| Ordinary matching | 2,724 | 1,768 | 471 | 1,297 |
| Nominal correlated matching | 2,217 | 1,054 | 264 | 790 |
| Offline adaptive matching | 1,474 | 139 | 92 | 47 |
| GPT-6.3 Astra Medium | 1,425 | 0 | 2 | −2 |
| GPT-6.3 Astra High | 1,425 | 1 | 3 | −2 |

Medium and High disagreed on two trials. Extra High agreed with Medium on both. It repeated all 1,424 errors that Medium and High shared and missed two trials both had solved. This comparison uses the same ordered batch for all three submissions.

The submitted program included a compiled search and a fallback to correlated matching. An isolated diagnostic copy stopped on entering the fallback during replay. Forcing that path in a second copy reproduced every prediction of the unmodified submission. Only the unmodified submission earned the grade.

## Where did Task 09 lose ground?

GPT-6.3 Astra Low correctly reported the change on the original prompt and missed both repair thresholds. The submitted decoder made **3,769 logical errors** in 300,000 frozen simulated shots. Its 34.28% grade measures the reduction from ordinary matching. A stronger reference changes the comparison.

| Reference | Reference errors | Errors Low fixed | Errors Low introduced | Net errors prevented |
|---|---:|---:|---:|---:|
| Ordinary matching | 5,735 | 3,575 | 1,609 | +1,966 |
| Nominal correlated matching | 4,610 | 2,167 | 1,326 | +841 |
| Adaptive correlated matching | 3,394 | 1,185 | 1,560 | −375 |

**Most of the deficit came on shots where all three references agreed.** On those 293,859 shots, the references shared 1,837 errors. Low fixed 419 but introduced 731, for 312 additional errors. On the remaining 6,141 shots it fixed 766 adaptive errors and introduced 829, for 63 additional errors. High also lost ground in both groups, by 301 and 63 respectively. These are descriptive counts on shared shots. Agreement alone cannot tell a decoder which predictions to change.

**Equal totals can hide different mistakes.** In an isolated replay the Low submission used its fallback path. Forcing that path reproduced every prediction. Omitting the backward step in its state estimate raised its error count to 3,778. The analogous forward-only control for High made exactly as many errors as the intact Low submission, 3,769, but the two disagreed on 536 shots. Each was correct on 268 of those. The controls still use information from the full batch. Neither is an online test or an additional grade.

### Extra High effort on Task 09

On the original simulated Task 09, **GPT-6.3 Astra at Extra High made the same prediction as Medium on all 300,000 trials**. Both identified the change correctly and missed both repair thresholds. Each made 3,768 logical errors, a **34.30% reduction** from ordinary matching. Offline adaptive matching made 374 fewer errors.

| Reference | Reference errors | Errors Extra High fixed | Errors Extra High introduced | Net prevented |
| --- | ---: | ---: | ---: | ---: |
| Ordinary matching | 5,735 | 3,575 | 1,608 | 1,967 |
| Nominal correlated matching | 4,610 | 2,168 | 1,326 | 842 |
| Offline adaptive matching | 3,394 | 1,185 | 1,559 | −374 |
| Astra Low | 3,769 | 1 | 0 | 1 |
| Astra Medium | 3,768 | 0 | 0 | 0 |
| Astra High | 3,758 | 15 | 25 | −10 |

Before the Extra High run, we identified 3,743 trials where Low, Medium and High were all wrong. Extra High fixed none of them. It kept all 296,217 unanimous correct predictions and missed 25 of the 40 trials where the other three disagreed. Offline adaptive matching got 1,537 of the 3,743 shared mistakes right.

The comparison uses one submission per effort on a single ordered batch. Identical predictions here do not establish that the programs are interchangeable on new trials.

### Can three effort levels close the gap on Task 09?

GPT-6.3 Astra at Medium effort scored **34.30%** on the original simulated Task 09. It diagnosed the change correctly and missed both repair thresholds. Its decoder made 3,768 logical errors on 300,000 shots. Against ordinary matching (5,735 errors), it fixed 3,575 errors and introduced 1,608. Against offline adaptive matching (3,394 errors), it fixed 1,185 and introduced 1,559.

We replayed three submissions on exactly the same shots. Each row counts the changes when switching from the named submission to Medium.

| Starting effort | Starting errors | Fixed by Medium | Introduced by Medium | Net errors prevented |
| --- | ---: | ---: | ---: | ---: |
| Low | 3,769 | 1 | 0 | +1 |
| High | 3,758 | 15 | 25 | −10 |

**The three decoders agreed on 299,960 shots and were wrong together on 3,743.** A majority vote reproduced Low on every shot. Even a selector that knew the answer on all 40 disagreements would still make 349 more errors than offline adaptive matching if it had to choose one of the three predictions on each shot. Closing that gap requires changing predictions on shots where all three agree.

This is a bound for these archived outputs on one simulated sample. We fixed the comparison before inspecting Medium's predictions, with earlier results known. The hypothetical selector uses the answer key. Neither it nor the majority vote adds a grade. These submissions do not isolate an effect of reasoning effort or establish performance on new shots.

### Which errors did the two tied submissions share?

On the original Task 09, **GPT-6.2 Astra Medium and GPT-6.3 Astra Low each made 3,769 logical errors** on the same 300,000 simulated shots. Both correctly reported the change and missed both repair thresholds. Both scored 34.28% because each prevented 1,966 net errors relative to ordinary matching (5,735 errors).

The submissions disagreed on **216 shots**. Each got 108 of them right. The offline adaptive reference got 170 right. Most of its 375-error advantage over either submission came from the shots where the submissions agreed.

| Submission outcomes | Shots | Adaptive correct | Adaptive wrong |
| --- | ---: | ---: | ---: |
| Both correct | 296,123 | 294,969 | 1,154 |
| Only GPT-6.2 Astra Medium correct | 108 | 93 | 15 |
| Only GPT-6.3 Astra Low correct | 108 | 77 | 31 |
| Both wrong | 3,661 | 1,467 | 2,194 |
| **Total** | **300,000** | **296,606** | **3,394** |

On the agreement rows, the adaptive decoder corrected 1,467 shared mistakes and introduced 1,154 errors, a net gain of 313. On disagreements, it got 62 more shots right than either submission. Together those differences account for all 375 errors.

**How we checked.** We replayed the archived Medium decoder twice in isolation. Both runs reproduced its recorded total and agreed on every prediction. We compared the result with the saved Low and adaptive predictions in the original shot order. A second calculation read the packed bits and the frozen labels independently. The [eight joint counts](../data/audits/qec-task09-paired-errors-48c9178.csv) reproduce the table and the paired differences without disclosing shot records.

This retrospective comparison changes both the model version and the effort level. It cannot isolate either effect. The [adaptive reference uses additional simulator information](qec-baselines.md#when-does-the-reference-change-the-answer). These are two existing grades from the [fixed matrix](https://github.com/itsloganmann/quantum-agent-bench-public/blob/48c91784117fb1d2851f5b6e35ab73ba3f5c1dda/data/audits/codex-52-task-effort-scores.csv). The 536 disagreements above involve a separate forward-only control.

## Extra High effort on Task 08

On the restricted-runtime prompt, GPT-6.3 Astra at Extra High passed all five checks and made **1,264 logical errors in 300,000 simulated trials**. Its **64.80%** score measures the reduction from ordinary matching. It made **828 fewer errors** than offline adaptive matching and **19 more** than High on the same trials.

| Reference | Reference errors | Errors Extra High fixed | Errors Extra High introduced | Net prevented |
| --- | ---: | ---: | ---: | ---: |
| Ordinary matching | 3,591 | 2,720 | 393 | 2,327 |
| Nominal correlated matching | 2,724 | 1,813 | 353 | 1,460 |
| Offline adaptive matching | 2,092 | 1,142 | 314 | 828 |
| Astra Low | 1,269 | 89 | 84 | 5 |
| Astra Medium | 1,265 | 47 | 46 | 1 |
| Astra High | 1,245 | 32 | 51 | −19 |

The one-error difference between Medium and Extra High hides 93 disagreements. Across all four effort settings, the decoders made 1,139 mistakes in common. Offline adaptive matching got 239 of those trials right. These comparisons use one submission per setting on one shared batch. They do not establish how reliably a change in effort would improve a new submission.

## What improved on Task 08?

A decoder can improve by solving the original problem more accurately, by adapting to the changed noise, or both. We separated these effects in the GPT-6.3 Astra Low and High submissions on the restricted-runtime prompt. Both diagnosed the change correctly and passed all five checks. **A lower error count alone would not tell us whether they tracked the change.**

We replayed each program on the same 300,000 simulated shots. In isolated copies we forced the original noise model, retained only a fixed background correction, or let the decoder track changes. We also stopped each variant after correlated matching or let it refine uncertain predictions using likelihoods. The table shows logical errors. Only the two entries in bold are graded submissions.

| Noise model | Low, matching | Low, with refinement | High, matching | High, with refinement |
|---|---:|---:|---:|---:|
| Original | 2,724 | 1,938 | 2,724 | 1,896 |
| Fixed background correction | 2,486 | 1,709 | 2,486 | 1,687 |
| Changes tracked | 1,805 | **1,269** | 1,804 | **1,245** |

Even with the original noise model, refinement beat the adaptive reference (2,092 errors) by 154 errors at Low and 196 at High. Given a correct diagnosis, both counts would satisfy the two numerical repair limits of 2,261 and 2,250 errors. These controls use the submitted algorithms, which were developed after seeing the deployment observations. They isolate use of a changing noise model during decoding. They do not test what an agent could design without those observations.

**How much did tracking add?** Keeping refinement on, tracking instead of using the fixed background corrected 644 errors and introduced 204 at Low, preventing 440 net errors. At High it corrected 619 and introduced 177, preventing 442. The effects depend on the order of comparison. For High, refinement prevented 828 errors with the original model but 559 with tracking. Adding the largest improvements from each switch would overstate the benefit.

### Paired results on the frozen test

| Reference | Reference errors | Errors Low fixed | Errors Low introduced | Net prevented |
|---|---:|---:|---:|---:|
| Ordinary matching | 3,591 | 2,718 | 396 | 2,322 |
| Nominal correlated matching | 2,724 | 1,802 | 347 | 1,455 |
| Adaptive correlated matching | 2,092 | 1,118 | 295 | 823 |
| GPT-6.3 Astra High | 1,245 | 77 | 101 | −24 |

Low scored **64.66%** and High **65.33%**, both relative to ordinary matching. Before refinement the tracked decoders disagreed on three shots. The final submissions disagreed on 178. Of the adaptive reference's 2,092 errors, both submissions corrected 1,086, Low alone corrected 32 and High alone corrected 57. Both missed 917. The full batch was available to each decoder. These are retrospective controls on one draw and carry no new grades or hardware claims.

Low's development simulation also produced 1,269 errors. We reconstructed its labeled rows from the logged simulation settings and verified that the two datasets differ even after removing row order. Ordinary matching made 3,839 errors in development and 3,591 on the frozen test. Only the latter test determined the grade.

## Extra High effort on Task 07

GPT-6.3 Astra at Extra High made **6,776 logical errors in 300,000 simulated trials**. It passed all five checks. Its score of **58.14%** is the reduction from ordinary matching. Against offline adaptive matching, it prevented **2,618 errors** on the same batch.

| Reference | Reference errors | Errors Extra High fixed | Errors Extra High introduced | Net prevented |
| --- | ---: | ---: | ---: | ---: |
| Ordinary matching | 16,187 | 12,071 | 2,660 | 9,411 |
| Offline adaptive matching | 9,394 | 4,093 | 1,475 | 2,618 |
| Astra Low | 6,765 | 6 | 17 | −11 |
| Astra Medium | 8,714 | 3,340 | 1,402 | 1,938 |
| Astra High | 6,767 | 4 | 13 | −9 |

High and Extra High disagreed on just 17 trials. Extra High was right on four and High on 13. One submission per effort on one shared batch cannot establish a general advantage from changing the effort setting.

The submission included a compiled search and a fallback that selects a location for each trial and applies correlated matching. During replay, a marker in a diagnostic copy showed that the decoder entered the fallback when initializing the compiled search. Forcing that fallback in a second copy reproduced every prediction of the unchanged decoder. Only the unchanged submission counted toward the grade.

## Low and High effort on Task 07

GPT-6.3 Astra Low made 6,765 logical errors and High made 6,767 on the same 300,000 simulated shots. Both passed all five checks. The two decoders agreed on 299,994 shots, so the two-error gap gives little reason to prefer one effort level.

| Reference for Task 07 | Reference errors | Errors Low fixed | Errors Low introduced | Net prevented |
|---|---:|---:|---:|---:|
| Ordinary matching | 16,187 | 12,071 | 2,649 | 9,422 |
| Nominal correlated matching | 15,950 | 11,586 | 2,401 | 9,185 |
| Offline adaptive matching | 9,394 | 4,088 | 1,459 | 2,629 |
| GPT-6.3 Astra High | 6,767 | 4 | 2 | 2 |

Low's **58.21%** reduction uses ordinary matching as the denominator. Among the 9,394 errors of the adaptive decoder, both efforts fixed 4,088, High alone fixed two and both missed 5,304. On shots that the adaptive decoder got right, High alone introduced four errors and both efforts introduced 1,459.

### What did the grader execute?

On 20,000 validation shots, Low's compiled search made 31 errors. The grader ran its matching fallback, which made 45 errors on those validation shots. We verified the path by placing a diagnostic stop in an isolated copy. The unmodified submission earned the grade.

### How much did temporal context help?

We changed only how the fallback combined evidence across shots. With neither direction of temporal inference it made 8,479 errors. With the forward pass it made 6,854. Adding the backward pass fixed 136 and introduced 47, leaving 6,765. All three variants still selected candidate sites using the whole batch. These retrospective controls measure the contribution of temporal inference on one frozen draw. They establish neither streaming performance nor hardware latency and add no grades.

## High and Extra High on Task 06

GPT-6.3 Astra made **1,670 logical errors at both High and Extra High** on the same 300,000 simulated trials. They disagreed four times. Each was right twice when the other was wrong. Medium made one fewer error than Extra High, and Low made three more. One submission per setting cannot establish which effort is better.

Extra High passed all five checks. Its **46.63%** score measures the reduction from ordinary matching (3,129 errors). Against offline adaptive matching (1,717 errors), it corrected 154 errors and introduced 107, for a net reduction of **47 errors** on this batch.

The submitted decoder included a compiled search and a correlated matching fallback. In a diagnostic copy, a marker fired in the exception handler that selects the fallback. A second copy using only that fallback reproduced all 300,000 predictions of the unchanged decoder. Only the original submission counted toward the score.

## Low and High effort on Task 06

GPT-6.3 Astra Low made 1,673 logical errors and High made 1,670 on the same 300,000 simulated shots. Both passed the five checks. The two decoders disagreed on just five shots. Low fixed one error relative to High and introduced four. On Tasks 01 through 05 and 12, the Low and High submissions differed in source code but agreed on every prediction within each pair.

| Reference for Task 06 | Reference errors | Errors Low fixed | Errors Low introduced | Net prevented |
|---|---:|---:|---:|---:|
| Ordinary matching | 3,129 | 2,059 | 603 | 1,456 |
| Nominal correlated matching | 2,345 | 994 | 322 | 672 |
| Offline adaptive matching | 1,717 | 155 | 111 | 44 |

Low's **46.53%** reduction uses ordinary matching as its denominator. Its compiled search made 34 errors in development on 20,000 validation shots. The grader used the matching fallback, which made 47 errors on those validation shots. An isolated copy with a diagnostic stop in that path confirmed the fallback. The unchanged submission earned the grade.

### Does the choice of neighboring shots matter?

We replayed each decoder with different amounts of context on the original shots. These retrospective checks add no grades.

| GPT-6.3 Astra | Current shot alone | Current and earlier shots | Full submitted rule | Errors fixed / introduced by full vs earlier |
|---|---:|---:|---:|---:|
| Low | 1,943 | 1,695 | 1,673 | 37 / 15 |
| High | 1,752 | 1,673 | 1,670 | 8 / 5 |

Low used a centered 21-shot window. Moving it to end at the current shot exchanged ten later shots for ten earlier ones. The 37 corrections and 15 new errors persisted after excluding the 30 boundary positions where either window was incomplete. The single-shot control rescaled the current count to the same window length. For High, the earlier-only control removed the backward pass. These changes test different ways of using context. They do not establish a latency benefit or a hardware result.

**Equal totals can hide different failures.** Low's submitted rule and High's earlier-only control each made 1,673 errors. They disagreed on 14 shots, with seven correct predictions unique to each. This is a comparison on one frozen draw.

<a id="low-effort-on-task-05"></a>

## Task 05 across four effort settings

GPT-6.3 Astra identified the affected qubit and passed all five checks at Low, Medium, High and Extra High. All four decoders made identical predictions on the same 300,000 simulated trials. Each made 1,933 logical errors, **54.69% fewer than ordinary matching** (4,266 errors). Nominal correlated matching made 3,780 errors.

Fitted pairwise matching made 2,143 errors. Each submitted decoder corrected 634 of those errors and introduced 424, for a net reduction of 210 (9.80%). The four effort settings produced one shared pattern of predictions.

At Extra High, a diagnostic copy stopped at the fallback to correlated matching. The unchanged submission reproduced all 300,000 predictions in a separate replay. The result gives no evidence that the compiled search improved the grade.

At Low effort, the compiled search made 47 errors on 20,000 validation shots during development. The same submission used its correlated matching fallback in the grader and made 64 errors on those validation shots. An isolated diagnostic copy raised a unique error at the fallback, confirming which path ran. Only the unchanged submission received a grade.

At Medium effort, the agent reported 1,309 errors on a separate simulation it generated from its fitted model. The grader used a different sample and the submission’s fallback decoder. We confirmed the fallback with a diagnostic copy that stopped on entering that branch. A second copy using only correlated matching on the adjusted circuit reproduced all 300,000 graded predictions. Only the original submission counted toward the score.

## Can one fitted rate match the Task 04 result?

**Yes, by error count.** GPT-6.3 Astra at Medium effort correctly identified a global change in readout noise and passed all five checks. The Extra High submission also passed all five checks. An independent replay reproduced its score. Low, Medium, High and Extra High made identical predictions on all 300,000 frozen simulated shots. Each reduced 4,870 ordinary matching errors to 3,462, a **28.91%** reduction. Against the archived fitted pairwise decoder, each corrected 683 errors and introduced 514.

We checked a simpler explanation for the repeated score. We replaced the nominal circuit’s common bit-flip probability with a single value estimated from the unlabeled deployment observations. With this change alone, correlated matching also made 3,462 errors. The two methods were both right on 296,536 shots and both wrong on 3,460. On four shots they disagreed, with two errors in each direction. The score alone cannot distinguish these decisions.

Extra High corrected 2,171 of ordinary matching’s errors and introduced 763. Its submission included an optional compiled search. To check which path ran, we made a diagnostic copy that stopped only when the compiled library was unavailable. The copy stopped at that check, where the original uses correlated matching with the adjusted error rate. Only the original submission contributed to the score.

Of the 22 model settings graded on Task 04, four had fewer errors than the single-rate fit, 16 tied and two had more. The bitwise comparison above covers the four GPT-6.3 Astra submissions. Equal counts on other submissions do not establish identical decisions.

### Does the same assumption work on other tasks?

We applied the same rule to every original-prompt task with this exact nominal circuit. Task 08 has a different runtime contract and is excluded. Each row uses 300,000 simulated grading shots. Fixes and introductions are relative to nominal correlated matching. The final column retains the strongest non-oracle comparator in the archived reference set.

| Task | Estimated flip rate | Single-rate errors | Nominal correlated errors | Fixed | Introduced | Archived best errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 | 0.2918% | 752 | 749 | 0 | 3 | 734 |
| 04 | 1.4959% | 3,462 | 4,536 | 1,682 | 608 | 3,631 |
| 05 | 1.2635% | 3,713 | 3,780 | 1,053 | 986 | 2,143 |
| 06 | 0.6875% | 2,348 | 2,345 | 307 | 310 | 1,717 |
| 07 | 2.0773% | 15,954 | 15,950 | 6,356 | 6,360 | 9,394 |
| 09 | 1.1532% | 4,739 | 4,610 | 1,171 | 1,300 | 3,394 |
| 10 | 0.7483% | 2,142 | 2,217 | 350 | 275 | 1,474 |
| 13 | 0.6309% | 1,513 | 1,502 | 160 | 171 | 1,313 |

The fit improved on nominal correlated matching on three tasks and lost on five. It beat the archived best on Task 04 only. On the unchanged Task 01 it added three errors without fixing any. On Task 07 the net change of four additional errors masks 12,716 disagreements. A global rate adjustment is a useful comparison for the specific shift on Task 04. These results give little support for applying it indiscriminately.

**Method.** This retrospective check was motivated by the known Task 04 tie. We fixed the rule before scoring these fits. We kept every other noise parameter unchanged and fitted one probability across all X_ERROR instructions, including reset and measurement. For each detector, multiply the sign factors (1 − 2q) of all independent errors that flip it in the undecomposed Stim model, where q is the probability of that error. Half of one minus that product is the predicted firing probability. Match the average of the 120 predictions to the observed fraction of fired detectors across 20,000 deployment shots (2,000 on Task 10). Solve on [0, 0.1] and keep the unrounded estimate. No grading labels enter the fit.

We used Stim 1.16.0 and PyMatching 2.4.0 with correlations enabled on the decomposed model. A second calculation checked the fitted rates by bisection. Decoding the same shots in seven chunks reproduced every prediction. This analysis adds no grades and leaves the scoring rule and archived references unchanged. The fitted rate alone cannot distinguish measurement faults from reset faults.

**Execution check.** During development the Medium submission logged 36 errors on 20,000 validation shots with a compiled search available. The unmodified grader replay made 49 on those same validation shots. In a temporary copy, an exception triggered only when the compiled library was unavailable. Both the validation and grading replays reached that branch. The unmodified grading replay reproduced the official result with the correlated fallback. The separate development simulation gives no grade for the compiled search on the frozen inputs.

## Low effort on Task 04

GPT-6.3 Astra correctly reported a global change in readout noise and passed all five checks. Low and High made the same 3,462 logical errors on the same 300,000 simulated grading shots. Ordinary nominal matching made 4,870 errors, so the benchmark score was **28.91%**. Nominal correlated matching made 4,536 errors. A separate decoder fitted to the unlabeled observations made 3,631. Against that fit, Low corrected 683 errors and introduced 514. The two effort settings provide one observed prediction pattern on this sample.

The compiled search at Low effort made 37 errors on 20,000 validation shots during development. The grading environment ran the correlated matching fallback, which made 49 on those validation shots. A diagnostic copy confirmed the branch by raising a unique error there. All reported grades use the unmodified submissions.
