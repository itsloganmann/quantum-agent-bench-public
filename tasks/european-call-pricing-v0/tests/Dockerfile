FROM python:3.12.13-slim-bookworm
ENV OPENBLAS_NUM_THREADS=1
RUN python -m pip install --no-cache-dir qiskit==2.2.3 numpy==2.2.6 scipy==1.15.3
WORKDIR /app
COPY . /tests/
# The worker runs as uid 65534, even when the build context uses umask 077.
RUN chmod 0644 /tests/isolated_candidate.py
