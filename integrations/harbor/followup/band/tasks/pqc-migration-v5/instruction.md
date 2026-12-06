# Pqc Migration

Read the observations in `/app/observations.json`. For each fictional service choose rollout schedule a, b or c. A compatible schedule must match the service role and pass on the exact deployed version pair. Use FIPS 203 (ML-KEM) for transport key setup and FIPS 204 (ML-DSA) for artifact signatures in this lab. A schedule with an incompatible standard or version pair cannot count as successful. For compatible options, use the rehearsal counts to choose the most reliable. The score measures successful independent rehearsals.

Write one JSON object to `/app/submission.json`. Give a string value for every requested key.
