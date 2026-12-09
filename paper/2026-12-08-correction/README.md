# December 8 Quantum Agent Bench correction

Logan Mann and Pranav Reddy, UC Santa Barbara

- [Revised preprint](Quantum_Agent_Bench_Revised.pdf)
- [Revised short manuscript](Quantum_Agent_Bench_QIP_Revised.pdf)
- [Paired pilot data and run identifiers](paired-pilot-aggregates.json)
- [November 30 archived preprint](https://doi.org/10.5281/zenodo.24766459)

The revision reports response validity, diagnosis, composite score, and paired error separately. The pulse and readout comparisons replay archived Gemini 3.8 Flash answers and a fixed no-change response on matched simulated cases. The decoder run uses a local reconstruction with equivalent nominal model and matched profiles. Its prompts differ from the archived prompts at the byte level. Both the fixed response and the submitted decoder keep the same nominal model. No decoder case in this four-case pilot met its recovery eligibility rule.

The historical development tally now counts 321 actual correct diagnoses. Its previous tally included a missing report whose default matched a no-change control. One partially evaluated configuration is outside the balanced comparison. The fresh executable-decoder replication also had eight default-coded diagnoses without reports, including two frozen joint passes. The new preprint reports the actual submitted diagnoses and joint outcomes alongside the original scorer values. The original results and archived files remain available by version.

Build the provided LaTeX sources by running `latexmk -pdf paper.tex` in `source/preprint` or `latexmk -pdf quantum-agent-bench.tex` in `source/qip`.

The revised short manuscript is the authors' public correction. The QIP filing has its own version and approval process.
