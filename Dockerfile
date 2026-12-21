FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends libseccomp2 g++ \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY pyproject.toml README.md LICENSE NOTICE ./
COPY src ./src
COPY envs/readout_drift ./envs/readout_drift
RUN python -m venv /opt/qab && /opt/qab/bin/python -m pip install --no-cache-dir .

FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends libseccomp2 \
    && rm -rf /var/lib/apt/lists/* && useradd -m scorer
COPY --from=0 /opt/qab /opt/qab
ENV PATH="/opt/qab/bin:$PATH"
WORKDIR /opt/qab-checks
COPY scripts/check_sandbox.py scripts/check_readout.py ./
USER scorer
CMD ["python", "check_sandbox.py"]
