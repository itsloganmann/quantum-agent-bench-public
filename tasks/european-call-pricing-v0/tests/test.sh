#!/bin/sh
set -eu
mkdir -p /logs/verifier
chmod 0755 /logs/verifier
OPENBLAS_NUM_THREADS=1 python /tests/verify.py --candidate /app/candidate.py --output /logs/verifier --isolated
