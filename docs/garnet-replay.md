# Fresh physical readout replay on IQM Garnet

The December 9 replication acquired **8,192 physical shots** on IQM Garnet. Each shot prepared one qubit and read it three times. Four circuits supplied 4,096 shots for calibration, and four supplied 4,096 independent shots for grading. Both groups contain the same two preparation labels under the same two settings.

| Rule applied to the fresh grading measurements | Balanced accuracy |
| --- | ---: |
| First reading | 50.00% |
| Majority of three readings | 49.90% |
| Lookup table fitted on fresh calibration measurements | 67.24% |
| Previously submitted GPT-6.2 Astra rule | 67.02% |
| Previously submitted GPT-6.2 Sol rule | 67.02% |

The two previously submitted rules each scored 65.75% on the earlier acquisition. Here the archived model outputs were frozen and replayed on an independently acquired grading set. The 67.02% rows measure repeatability of those rules on Garnet. The lookup uses only the separate fresh calibration group. The result covers one device and protocol.

## Eight models on the original acquisition

At high effort, all eight models matched the calibration lookup at **65.75%** balanced accuracy. The first reading scored 50.56%, a constant rule scored 50.00%, and the best mapping in hindsight reached 65.82%.

| Models | Efforts with a score of 65.75% |
| --- | --- |
| GPT-6.2 Astra and Sol | Low, medium, high, extra-high, max, ultra |
| GPT-6.1 Terra and Sol | Medium, high, extra-high, ultra |
| GPT-6 Astra, Sol and Luna, GPT-5.6 Luna | High |

All comparisons used the same sealed prompt and archived measurements. At max effort, both GPT-6.1 submissions used tools outside the fixed-response protocol. Neither received a grade. Only the two frozen GPT-6.2 rules above were tested on fresh shots.

Created using IQM Resonance. [Existing hardware task and grader](../integrations/harbor/hardware_readout/)
