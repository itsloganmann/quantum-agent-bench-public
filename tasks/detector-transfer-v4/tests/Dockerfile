# Use the compiler toolchain for platforms without a Stim wheel.
FROM python:3.12.13-bookworm AS setup
RUN python -m pip install --no-cache-dir numpy==2.2.6 stim==1.16.0
WORKDIR /build
ENV PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1
COPY simulator.py /build/
RUN python -c 'from simulator import generate; import json; print(json.dumps(generate("detector-transfer-v4", "practice/harbor-v1")[1], allow_nan=False))' > /build/reference.json

FROM python:3.12.13-slim-bookworm
WORKDIR /app
COPY --from=setup /build/reference.json /tests/reference.json
COPY verify.py test.sh /tests/
RUN chmod 755 /tests/test.sh
