#!/bin/sh
set -eu
umask 077
exec python /tests/verify.py /tests/reference.json /app/submission.json /logs/verifier
