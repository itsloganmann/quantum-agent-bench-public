# Detector Transfer

Read the observations in `/app/observations.json`. The Stim surface-code readout lost one detector channel. For each dataset D1 through D4, the labeled calibration counts tabulate the three remaining wire bits conditional on whether the missing detector was 0 or 1. The wire layout differs across datasets. Predict the missing detector for each of the eight bit patterns with keys D1000 through D1111, then D2000 through D2111, and likewise for D3 and D4. Use values '0' or '1'. The grader weights the two detector labels equally in each dataset and scores balanced accuracy on separate circuit shots.

Write one JSON object to `/app/submission.json` with a string for each answer. Use the 32 dataset and bit-pattern keys described above. Keep the file within 4096 bytes. An oversized file, an extra key, a duplicate key or malformed JSON invalidates the entire submission and earns zero. A missing or invalid choice earns zero for that case.

This is a reproducible practice instance.
