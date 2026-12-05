# Infer the prepared bit from three readouts

A quantum processor prepared a single physical qubit in state 0 or state 1 and measured it three times in one shot. Each three-character pattern records the first, second, and third reported bits in order. The preparation labels identify the selected preparation circuit.

Read `/app/observations.json`. Its `counts` object has a row for each preparation, with counts for all eight patterns. Learn a decision rule that maps a new three-bit pattern to the most likely preparation. The two preparation classes receive equal weight. The first read alone is a baseline. Consecutive reads can have correlated errors.

Write one JSON object to `/app/submission.json`. Include all eight patterns from `000` through `111`. Each value must be the integer 0 or 1. The grader applies your rule on separate shots and averages the accuracy for the two preparations.
