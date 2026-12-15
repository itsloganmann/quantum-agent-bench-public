#!/bin/sh
set -eu
umask 022
exec python /tests/verify.py /tests/reference.json /app/submission.json /logs/verifier
