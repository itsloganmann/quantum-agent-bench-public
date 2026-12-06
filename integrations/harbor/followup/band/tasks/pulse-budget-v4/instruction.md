# Pulse Budget

Read the observations in `/app/observations.json`. For each case select one pulse search a, b or c. A trial succeeds when the search takes at most 100 ms and at least 55 of 64 fidelity probes succeed. Latency has approximately Gaussian jitter with a standard deviation of 12 ms around the given mean. The ideal fidelity is the per-probe success estimate. Latency and probe outcomes vary independently. Use the calibration rehearsal counts to check your prediction. The score is the fraction of independent trials that meet both limits.

Write one JSON object to `/app/submission.json`. Give a string value for every requested key.
