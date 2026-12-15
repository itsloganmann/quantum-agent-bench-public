FROM python:3.12-slim
ENV OPENBLAS_NUM_THREADS=1
WORKDIR /app
RUN python -m pip install --no-cache-dir qiskit==2.2.3 numpy==2.2.6 scipy==1.15.3
COPY example.json candidate.py /app/
