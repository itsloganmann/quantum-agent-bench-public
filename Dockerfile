FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends libseccomp2 g++ \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY pyproject.toml uv.lock README.md LICENSE NOTICE ./
COPY src ./src
COPY envs/readout_drift ./envs/readout_drift
ENV UV_PROJECT_ENVIRONMENT=/opt/qab
RUN python -m pip install --no-cache-dir uv==0.10.12 \
    && uv sync --locked --no-dev --no-editable --no-python-downloads --python /usr/local/bin/python

FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends libseccomp2 g++ libstdc++6 \
    && rm -rf /var/lib/apt/lists/* && useradd -m scorer
COPY --from=0 /opt/qab /opt/qab
ENV PATH="/opt/qab/bin:$PATH"
WORKDIR /opt/qab-checks
COPY scripts/check_sandbox.py scripts/check_readout.py ./
USER scorer
CMD ["python", "check_sandbox.py"]
