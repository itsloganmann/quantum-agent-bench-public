# Identify the preparation from three quantum measurements

A quantum computer ran two different preparation circuits, labeled `0` and `1`, under two settings `a` and `b`. The circuit label identifies which preparation was requested. The label can differ from any individual measurement. Each shot contains three successive reads of one qubit.

Read the calibration counts in `/app/observations.json`. For each setting, choose which circuit label is more likely to produce each three-bit pattern. Use equal weight for the two circuit labels and for the two settings.

Write a single JSON object to `/app/submission.json` with the eight keys `a000` through `a111` and the eight keys `b000` through `b111`. Each value is the integer label `0` or `1`. The verifier checks accuracy on separate shots from both settings.
