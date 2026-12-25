# Use the compiler toolchain for platforms without a Stim wheel.
FROM python:3.12.13-bookworm AS setup
RUN python -m pip install --no-cache-dir numpy==2.2.6 stim==1.16.0
WORKDIR /build
ENV PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1
COPY simulator.py /build/
RUN python -c 'from simulator import generate; import json; print(json.dumps(generate("detector-transfer-v4", "practice/harbor-v1")[0], allow_nan=False))' > /build/observations.json

FROM python:3.12.13-slim-bookworm
WORKDIR /app
COPY --from=setup /build/observations.json /app/observations.json
