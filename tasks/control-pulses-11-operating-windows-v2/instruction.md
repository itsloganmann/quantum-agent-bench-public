# Control pulses 11 | Angle and detuning

Choose one pulse correction per operating window. The measured drive residuals are in radians for X, Y and Z. Each listed correction adds its three numbers to the residual. The ideal drive is [pi, 0, 0]. The grader simulates new drive samples and counts the fraction of gates with average fidelity at least 0.993 to an ideal X gate. The rehearsal counts come from a smaller calibration sample than the residual summary. After adding the ideal drive, a vector (x,y,z) of length r has fidelity (4*(x/r)^2*sin(r/2)^2+2)/6. Each option lists its own `rehearsal_passes`. The window's `rehearsal_gates` gives the number of trials shared by all options.

Read the eight entries in the windows object in `/app/observations.json`. Write `/app/submission.json` as a single JSON object with exactly the keys W01 through W08. For each key supply a pair such as `["hold", "No correction needed"]`. The first value must be one of that window's option names, "hold", "a", "b", "c" or "d". Only the chosen option affects the score.

Keep the file within 8192 bytes. An oversized file, an extra key, a duplicate key or malformed JSON invalidates the entire submission and earns zero. A missing or invalid choice earns zero for that window.

This is a reproducible practice instance. Its measurements are separate from the archived evaluation.
