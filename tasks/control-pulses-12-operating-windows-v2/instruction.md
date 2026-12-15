# Control pulses 12 | Phase and detuning

Choose one pulse correction per operating window. The measured drive residuals are in radians for X, Y and Z. Each listed correction adds its three numbers to the residual. The ideal drive is [pi, 0, 0]. The grader simulates new drive samples and counts the fraction of gates with average fidelity at least 0.993 to an ideal X gate. The rehearsal counts come from a smaller calibration sample than the residual summary. After adding the ideal drive, a vector (x,y,z) of length r has fidelity (4*(x/r)^2*sin(r/2)^2+2)/6. The rehearsal column shows passes out of separately sampled rehearsal gates for every correction, using the same samples across choices.

Read `/app/observations.json`. Write `/app/submission.json` as one object with all eight window IDs. Use `[option, "one short reason"]` as each value. Only the outcome of the chosen option contributes to your score.

This is a reproducible practice instance. Its measurements are separate from the archived evaluation.
