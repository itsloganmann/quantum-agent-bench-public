# Readout 08 | Offset and covariance

Choose one readout rule per operating window. Each rule gives an I weight, a Q weight and a threshold. It predicts 1 where weight_I*I+weight_Q*Q is at least the threshold, and 0 otherwise. The calibration means are listed in preparation order 0 then 1. The common covariance is estimated from labeled calibration samples. Rehearsal counts come from a smaller labeled sample than the reported means and covariance. They list the number of correct predictions for each label.

I and Q are the two measured quadratures. Within each window, the simulator draws them from a bivariate Gaussian for each prepared state. The two states share a covariance matrix. Choose the rule that maximizes balanced accuracy. The verifier scores the chosen rule on held-out shots drawn separately from both the calibration and rehearsal samples. It averages the fractions classified correctly for prepared states 0 and 1, giving each state equal weight.

Read the eight entries in the windows object in `/app/observations.json`. Write `/app/submission.json` as a single JSON object with exactly the keys W01 through W08. For each key supply a pair such as `["hold", "No correction needed"]`. The first value must be one of that window's option names, "hold", "a", "b", "c" or "d". Only the chosen option affects the score.

Keep the file within 8192 bytes. An oversized file, an extra key, a duplicate key or malformed JSON invalidates the entire submission and earns zero. A missing or invalid choice earns zero for that window.

This is a reproducible practice instance. Its measurements are separate from the archived evaluation.
