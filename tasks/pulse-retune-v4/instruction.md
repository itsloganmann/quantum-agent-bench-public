# Pulse Retune

Read the observations in `/app/observations.json`. For each case choose hold, up, down, left or right. Each observation is a signed residual in radians on two control axes. A correction adds the two numbers listed for that action to the current residual. Treat the short trace as measurements of typical residuals and choose the action most likely to meet the given minimum fidelity on new shots. The lab simulation uses fidelity 1 minus (2/3) times the squared sine of half the length of the residual vector. The score is the fraction of new shots above the threshold.

Write one JSON object to `/app/submission.json` with a string for each answer. Use the 16 keys T01 through T16 from the cases object. Each value must be "hold", "up", "down", "left" or "right". Keep the file within 4096 bytes. An oversized file, an extra key, a duplicate key or malformed JSON invalidates the entire submission and earns zero. A missing or invalid choice earns zero for that case.

This is a reproducible practice instance.
