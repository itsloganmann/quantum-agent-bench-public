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

Created using IQM Resonance. [Existing hardware task and grader](../integrations/harbor/hardware_readout/)
