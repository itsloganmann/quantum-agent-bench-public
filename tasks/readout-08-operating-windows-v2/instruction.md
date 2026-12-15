# Readout 08 | Offset and covariance

Choose one readout rule per operating window. Each rule gives an I weight, a Q weight and a threshold. It predicts 1 where weight_I*I+weight_Q*Q is at least the threshold, and 0 otherwise. The calibration means are listed in preparation order 0 then 1. The common covariance is estimated from labeled calibration samples. Rehearsal counts come from a smaller labeled sample than the reported means and covariance. They list the number of correct predictions for each label. The grader averages the correct fractions for labels 0 and 1 on independent readouts.

Read `/app/observations.json`. Write `/app/submission.json` as one object with all eight window IDs. Use `[option, "one short reason"]` as each value. Only the outcome of the chosen option contributes to your score.

This is a reproducible practice instance. Its measurements are separate from the archived evaluation.
