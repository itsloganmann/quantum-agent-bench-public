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

At high reasoning effort, GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6.1 Sol, GPT-6 Astra, GPT-6 Sol, GPT-6 Luna, and GPT-5.6 Luna all scored **65.75%** balanced accuracy. The calibration lookup also scored **65.75%**. The first-reading rule scored **50.56%** and the constant rule scored **50.00%**. The best mapping on the realized grading outcomes scored **65.82%**. All eight grades used the same sealed task prompt and archived IQM Garnet measurements. The six added model runs used those existing acquisitions.

GPT-6.2 Astra and GPT-6.2 Sol also completed the same task at medium reasoning effort. Both graded at **65.75%** on the original archived measurements, exactly matching their high-effort scores. Both new submissions replayed with the same grader. The medium-effort comparison uses one submission per model and the original calibration and grading acquisitions.

At low reasoning effort, both models again scored **65.75%**. Both submissions replayed with the same grader and original measurements.

Both models also scored **65.75%** at extra-high, max and ultra effort on the original acquisition. All six of these submitted answers replayed against the same archived measurements.

GPT-6.1 Terra and GPT-6.1 Sol each scored **65.75%** at medium effort. These two new submissions used the original calibration and grading acquisitions. Both grades replayed without acquiring additional hardware shots.

At extra-high effort, GPT-6.1 Terra and GPT-6.1 Sol each again scored **65.75%** balanced accuracy. Both new submissions independently replayed on the same original acquisitions. The fresh acquisition comparison above still uses the two previously archived rules.

At ultra effort, both models also scored **65.75%** balanced accuracy. The two new submissions independently replayed against the same original archived measurements.

For GPT-6.1 Terra and GPT-6.1 Sol at max effort, both attempts on the original acquisition recorded tool calls outside the fixed-response protocol. Both are unscored. No additional hardware shots were taken.

Created using IQM Resonance. [Existing hardware task and grader](../integrations/harbor/hardware_readout/)
