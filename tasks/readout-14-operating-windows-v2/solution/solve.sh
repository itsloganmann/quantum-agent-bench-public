#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
exec python "$(dirname "$0")/solve.py"
