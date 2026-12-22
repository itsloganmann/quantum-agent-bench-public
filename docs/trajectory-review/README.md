# Review a Quantum Agent Bench trajectory

**Can a model improve readout and still misdiagnose drift?** Yes. On the same unchanged simulation in Readout 13, 18 of 26 graded attempts reported a change. Of those 18, 17 lowered the state assignment error. One increased it. The model can improve on a poorly chosen starting rule even when the device is stable.

[Check the 26 rows](readout-13.csv) · [Find a task or model](attempts.csv) · [Follow the events](events.csv) · [Inspect the checks](checks.csv)

This audit uses the [frozen scores at 33148b4](https://github.com/itsloganmann/quantum-agent-bench-public/blob/33148b4c44c85a09de9a054e0374f0b07c14617f/data/audits/codex-52-task-effort-scores.csv). It changes no grade. These are repeated attempts on shared cases, so the fractions do not estimate rates across independent devices. The public files support a recount of these observations. The reason for each decision remains open. Independently assigning causes still requires the original evidence.

## Check a finding without running code

1. Find the task, version, model and effort in [attempts.csv](attempts.csv). Its ID gives the row in the frozen matrix, counting from one after the header. For example, Q2186 is data row 2186.
2. Check the `link` column. Only IDs marked `matched` have entries in [events.csv](events.csv), [checks.csv](checks.csv) and [commitments.csv](commitments.csv). Search those files for the ID to follow the attempt. For other IDs, the public evidence stops at the matrix and the attempt row.
3. For all 26 graded Readout 13 settings, [readout-13.csv](readout-13.csv) adds the two change checks and the stable case’s assignment errors.

| Example | What to check | What follows |
| --- | --- | --- |
| **Q2186** · Readout 13 · GPT-6.3 Astra Medium | In [Readout 13](readout-13.csv), the stable case has a false alarm. The submitted error is 0.041125 instead of 0.041500. The separate shifted case was missed. | Error fell by **0.0375 percentage points** on the stable case. Both change checks failed. The archived score is zero. The single message record cannot explain the cause. |
| **Q0158** · Control pulses 04 · GPT-6.3 Astra Medium | In [checks](checks.csv), divide 45,492 successes by 65,536 trials. The best option in each of eight windows would give 45,578 successes in total. | The score is **69.42%**. The difference is only 86 successes. One window was below its best available option. Hindsight uses grading outcomes the solver could not see. |
| **Q0394** · Control pulses 08 · GPT-6.1 Sol | Find the five messages on lines 3 to 7 in [events](events.csv). The [check](checks.csv) records a repair gap for both submitted pulses. The [score](attempts.csv) is 45.40%. | Both pulses fell short on that check. A flag on each pulse does not imply a zero task score. |
| **Q1356** · Error correction 12 · GPT-6.3 Astra Extra High | In [events](events.csv), command records at lines 26, 30 and 32 failed. In [checks](checks.csv), all five flags are one. There were 353 logical errors in 300,000 simulated shots. | A failed command does not establish a failed repair. Against [989 errors with ordinary matching](../qec-repairs.md#did-more-effort-change-the-decisions-on-task-12), the reduction is (989 − 353) / 989 = **64.31%**. |
| **Q2609 and Q2615** · Qubit preparation · GPT-6.2 Astra and Sol High | Both match the [calibration lookup](../garnet-replay.md#eight-models-on-the-original-acquisition) at 65.75%. The check counts three of 16 patterns where another assignment would have scored higher on this batch. | The best fixed mapping in hindsight reached 65.82%. The observed gap leaves little room to distinguish these submissions. The pattern count alone does not tell you how many shots were lost. |
| **Q2691** · European call pricing · GPT-6 Sol High | Line 3 records a completed message. All eight circuit checks recorded exceptions. Compare **Q2654**, which has no circuit exceptions and a score of 32.60%. | A completed reply can still fail to produce a working circuit. A circuit that runs can still price poorly. |

All 26 graded Readout 13 settings now have verified log links. The [earlier review](https://github.com/itsloganmann/quantum-agent-bench-public/blob/d6f5158ed847720a39343b84c0629006fcc2f455/docs/trajectory-review/readout-13.csv) covered 18. To reproduce the opening claim, count rows with `false_alarm = 1`. Within that subset count rows where `submitted_error < installed_error`. Q2206 is the exception. Then sum `missed_shift` independently to find the five misses on the shifted case. Both error columns refer only to the stable case. They measure assignment mistakes. A physical flip rate would require separate evidence.

Run `python3 docs/trajectory-review/check.py Q2186` to see the stable-case error change in percentage points. The checker subtracts the installed error of 0.041500 from each submitted error and multiplies by 100. A negative value means fewer assignment errors. Run it with `Q2206` to see the increase. The two change decisions are checked separately from this difference.

### Did the same attempt get both decisions right?

Each row in the [readout file](readout-13.csv) covers a stable case and a shifted case. Group rows by the two flags. Only **6 of 26** graded settings got both decisions right. For example, Q2229 correctly left the stable case labeled unchanged but missed the shift in the other case.

| Stable case | Detected the shift | Missed the shift |
| --- | ---: | ---: |
| Correctly reported no change | 6 | 2 |
| False alarm | 15 | 3 |

A constant “changed” answer would get 26 of the 52 individual decisions right and zero pairs right. Checking both decisions together exposes that shortcut. The archived grades are unchanged.

### Does the reference change the conclusion?

For Q1356, the [paired replay](../qec-repairs.md#did-more-effort-change-the-decisions-on-task-12) lets you check the comparison another way. Against ordinary matching the submission corrected 770 errors and introduced 134. That leaves 989 − 770 + 134 = 353. Against offline adaptive matching it corrected 25 and introduced 17, leaving 361 − 25 + 17 = 353. The same prediction record saved 636 errors against one reference and eight against the other. All four tested efforts made identical predictions on these shots.

**Passing all five checks did not guarantee fewer errors.** Among the 183 linked attempts that passed, 118 beat the stronger reference, one tied it and 64 made more errors. Q0917 passed with 52 errors, exactly matching the stronger reference on Task 03. Of the 87 linked attempts that missed a check, two made fewer errors than the stronger reference and 85 made more.

To check any linked decoder, find its `logical_errors` in [checks.csv](checks.csv). Match the task to [the archived references](../../data/audits/qec-headroom-by-condition-c5b0cf3.csv). Divide the reduction in errors by `ordinary_errors`, with a floor of zero, to recover the score. Subtract the submitted count from `best_archived_non_oracle_errors` to get the second comparison. A positive difference means fewer errors. Only the reference counts come from that earlier table. The 270 linked attempts come from this review. The 48 incomplete decoder traces stay outside both comparisons.

### Did a failed tool call mean the repair failed?

The [event records](events.csv) and [scientific checks](checks.csv) answer different questions. Among the 270 linked error correction attempts, 237 had at least one failed tool call. **162 of those 237 passed all five checks.** A tool can fail during exploration and the solver can still submit a working repair. Conversely, 12 attempts with no recorded tool failure missed a scientific check.

| Recorded tool failure | All five passed | At least one check missed |
| --- | ---: | ---: |
| Yes | 162 | 75 |
| No | 21 | 12 |

To recount, select `matched` error correction IDs in [attempts.csv](attempts.csv). Group them by whether `failed_tools` exceeds zero. For each ID, check that `reported`, `adequate_correct`, `diagnosis_correct`, `passed_absolute` and `passed_relative` are all one. Keep `logical_errors` separate. The other 48 graded decoder attempts have incomplete records. In 30, a command lacked a completion record. In four, a turn lacked a completion record. The remaining 14 had both gaps. All 48 stay outside this comparison. This table describes the linked attempts only. It cannot establish whether a failed tool call caused a later outcome.

## Check the whole archive

| Task versions | Linked grades | Grades without an exact log link | Unscored attempts | No grade |
| --- | ---: | ---: | ---: | ---: |
| 49 active | 1,537 | 48 | 24 | 939 |
| 3 retired | 84 | 0 | 0 | 72 |
| All 52 | 1,621 | 48 | 24 | 1,011 |

The first 142 recovered links cover 96 original pulse and readout attempts, 36 operating-window attempts and 10 showcase attempts. We also linked 34 decoder attempts and recovered the diagnosis flag from 102 already linked grade files. Two more qubit preparation logs and ten pricing logs complete the links for all 25 and 17 graded settings in those tasks, respectively. All 48 remaining gaps are decoder attempts. No new attempts were run.

For five pulse settings, the grade belongs to a separate attempt recorded after the first attempt went unscored. We linked the graded attempts only. Q0082 and Q0446 had unexpected tool activity on the second attempt and remain unscored. The five links add 22 messages and six submitted pulses. Each pulse had a recorded repair gap. Multiple messages in one turn count as one attempt.

A link requires the same task, version, model and effort, a grade matching within 0.00000001, a matching log digest and a closed sequence of recorded turns. Missing links may reflect incomplete provenance. A blank score is different from a verified zero. There are 2,704 matrix cells, including 1,669 graded cells. Only the 1,621 linked cells contribute to the event and check tables. The [earlier decoder study](../failure-analysis/) uses a different cohort. Do not add its counts to these.

From the repository root, run with Python 3.10 or later. No dependencies or network access are needed.

```sh
python3 docs/trajectory-review/check.py
python3 docs/trajectory-review/check.py Q1356
```

The first command checks file hashes, compares all matrix rows, reconciles 10,782 recorded events and 4,699 check rows, and recomputes the readout counts, 864 operating-window scores and 270 linked decoder scores. The second prints all public evidence for a single ID. If the live matrix has changed, provide the pinned copy with `--matrix PATH`.

## Interpret each file

- [Attempts](attempts.csv) includes every matrix cell. A matched row counts turns, completed messages and tool calls, failed tool calls and other recorded item types. A zero tool count means no tool calls were recorded. An empty count means the log could not be linked.
- [Events](events.csv) lists completed messages, commands, edits and tool calls in order. The 25 calls marked `mcp` use the Model Context Protocol. Their arguments stay private. Line numbers refer to the original event stream, including records omitted from this projection. A failed command has a reported failure or nonzero exit status. Activity groups recognize simple commands. Composite and ambiguous calls stay in `other`. The leading program is a limited syntax hint. A multi-line command starting with `cat` could also write or run code. These counts cannot certify compliance with a limit on [tool starts](../qec-tool-budget.md).
- [Checks](checks.csv) stores a count and its denominator. In the decoder rows, `logical_errors` counts errors. A one for a named pass flag means the check passed. A missing diagnosis field is unknown. `correct` and `best_in_menu` count successful trials. `below_best_windows` counts windows. The other rows count failed change checks, positive losses relative to available choices, cases above the observed minimum or circuit exceptions. Multiple checks can concern the same attempt. Do not sum them as distinct failures.
- [Source commitments](commitments.csv) identifies the original event log, receipt and separate grade file where available by SHA-256. For recovered logs without a standalone receipt, the receipt digest identifies the saved response record that binds the prompt and event log to the model and effort. Two independent runs can have identical grade files when the choices match. For the 34 additional decoder links, the receipt identifies the run ledger or the record of a separately verified recovery. Individual attempts had to finish even when a larger batch stopped early. For eight pricing attempts the receipt is a shared summary of model settings and submitted code hashes. We matched each submission to its separately recorded event digest and checked its eight case scores against the summary. A blank grade hash means the projection used the receipt directly. An authorized custodian can compare the bytes of the corresponding file. A matching digest binds a file to this snapshot. It cannot validate the physics.
- For the five recovered pulse attempts, `reported_fix_gap` counts submitted pulses flagged by the archived review. The denominator counts submitted pulses. This flag gives neither the size of the gap nor its cause. The receipt hash identifies the second capture and the grade hash identifies its separate review.
- The public projection omits raw prompts, private test cases, command contents, individual shots and submitted artifacts. Replaying the original run requires those restricted files. Two previously cleared excerpts show what a closer review looks like for a [moving fault](../failure-analysis/moving-fault-example.json) and a [validation shape error](../failure-analysis/validation-shape-example.json).

## Review the physics

Copy the following short form into a private note. A second reviewer should check the evidence independently. Keep restricted inputs and submissions out of public issues.

```text
Attempt ID, task version, model, effort
Claim being checked
Recorded lines, check name and denominator
Observed result, baseline and units
Independent calculation and strongest alternative explanation
Evidence missing or needed to resolve disagreement
Verdict for this claim (supported / contradicted / insufficient evidence)
Proposed change to a future task or check, if warranted
```

For an expert review, separate what the solver could observe, what it decided and what the verifier measured. Check the sign, units, time ordering, state labels and reference budget. Look for a stable control, an identifiable alternative and evidence that the action changes the outcome. The next Readout 13 draft separates the two decisions. For example, compare two histories with identical present measurements but different earlier calibrations. Ask separately whether drift occurred and whether the boundary should move.

For new scores, a versioned verifier must reproduce every criterion, threshold, pass and numeric result from the same inputs. A missing input or inconsistent replay leaves the result unscored. Expert review can identify a defect for a future version. Reviewer votes have no effect on points. Keep prior scores under their original protocol.

Following the [FrontierPhysics reporting distinction](https://artificialanalysis.ai/methodology/intelligence-benchmarking), report verifier success and overall pass separately. For each of three scheduled attempts, compute the raw task measure with the pinned grader on identical hidden inputs twice. To pass, both replays must agree and every required check in the task version must pass. For example, a decoder's error rate is the number of wrong logical bits divided by the number of shots. Show the count of each success type over all three attempts, the number unscored and the exact reference used. Missing or inconsistent attempts receive no numeric score and preclude a complete ranking. Preserve failed checks and report both errors removed and errors introduced.

For failure attribution we use the [FrontierPhysics authors’ review categories in Appendix E](https://arxiv.org/html/2611.06910v1#S3.SS4). Record every supported finding and cite the event or artifact. Review passing attempts too. Keep disagreement unresolved until checked. No expert verdicts have been assigned in this export.

| Codes | Questions for the reviewer |
| --- | --- |
| RIG, INT, PHY | Is the check independent? Was a material physical mechanism missed? Is the model or equation wrong? |
| REAL, LIT, INS | Was a real constraint violated, a required source misused or an instruction missed? |
| EXE, COH, SP | Did an implementation error persist, did the argument contradict itself or did the report obscure the result? |
| HAL, HACK | Is there direct evidence of an unsupported claim or prohibited attempt to manipulate the evaluation? |
| FALSE, RRMIS, MIS | Did task design reject a valid solution, was a rubric applied incorrectly or was a grading error immaterial to the outcome? |

Count each supported cause at most once per failed attempt. Several may apply. Compare like versions and settings only after all attempts have been reviewed. Use discrepancies to revise tasks under new versions. Never force category frequencies to match a paper.
