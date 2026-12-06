# Readout Window

Read the observations in `/app/observations.json`. Choose the threshold a, b or c that best assigns prepared qubit states on each window. A measurement below the threshold is assigned 0. Higher measurements are assigned 1. Each calibration means array is ordered state 0 then state 1. The two states have approximately Gaussian readings with the given common pooled noise. The grader measures balanced assignment accuracy on new readouts.

Write one JSON object to `/app/submission.json`. Give a string value for every requested key.
