# Estimate the prepared bit when three readouts disagree

A quantum computer prepared a physical qubit in state 0 or 1 and read it three times in order. Read the labeled calibration counts in `/app/observations.json`. Predict the probability that the preparation was 1 for each of the six patterns where the three reads disagree.

The two preparation groups receive equal weight, regardless of shot counts. The score is one minus the mean squared error of the predicted probabilities on a separate set of discordant shots, averaged equally across the preparations.

Write one JSON object to `/app/submission.json` keyed by `001`, `010`, `011`, `100`, `101` and `110`. Each value is a number from 0 to 1.
