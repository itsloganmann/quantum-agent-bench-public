#!/bin/bash
#SBATCH --job-name=qab-scorer-check
#SBATCH --cpus-per-task=2
#SBATCH --time=00:10:00
#SBATCH --mem=4G
set -eu
cd "${SLURM_SUBMIT_DIR:-$PWD}"
# Prepare .venv on a compatible login/build host first. No network access at runtime.
.venv/bin/python scripts/check_sandbox.py
.venv/bin/python scripts/check_readout.py
