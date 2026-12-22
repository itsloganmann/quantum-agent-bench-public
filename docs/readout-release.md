# Run the public readout grader

The current source supports macOS with `/usr/bin/sandbox-exec` and Linux x86-64 or
arm64 with Landlock ABI 3 or later and `libseccomp.so.2`. On Debian or Ubuntu
the library package is `libseccomp2`. The host kernel must permit both filters.
Use a dedicated virtual environment. The Linux process needs no root privileges,
network access, user namespaces, or Docker socket. An unsupported worker must
stop before it runs a solution. Use a different worker if isolation fails.

```sh
uv sync --locked --python 3.12 --link-mode copy
uv run --locked python scripts/check_sandbox.py
uv run --locked python scripts/check_readout.py
env -u MISMATCH_SEED -u MISMATCH_ABLATE uv run --locked python -Im qec_drift.readout_drift.evaluate --quick --tier hard --report report.json
```

For Docker, build the wheel into an isolated virtual environment and run as the included
non-root user. The container uses the host kernel.

```sh
docker build -t qab-check .
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges qab-check
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges qab-check python check_readout.py
```

For Slurm, build the environment on a compatible node at the same shared path.
Run [the CPU check](../scripts/check_scoring.sbatch) from the checkout under the
site's approved job process. This tests the assigned compute node. A login-node
check alone cannot verify the compute node. The script requests no GPUs, starts
no training and submits no jobs itself. Keep provider credentials and hidden data
out of this environment. Apply the site's CPU, memory, time and process limits.
These checks cover the offline scorer only. Use a dedicated worker with quotas for
untrusted input. The readout solver can write only its bounded output file. On Linux
it has a 3 GiB address space ceiling and respects stricter node limits. The general
decoder runner supports child workers over private pipes. Shared semaphore pools
that require writing to the host's /dev/shm are outside its Linux permissions.

## Archived macOS release

Download the [`qec-drift` 0.3.0 wheel](https://doi.org/10.5281/zenodo.24754604). It includes the grader and a calibration-only solution. The grader runs the solution in a separate process under `/usr/bin/sandbox-exec` on macOS.

From a fresh directory containing the release wheel, run:

```sh
uv init --bare --no-workspace --name qab-readout-replay --python 3.12.13
uv add --python 3.12.13 --link-mode copy ./qec_drift-0.3.0-py3-none-any.whl \
  numpy==2.5.4 scipy==1.18.1
env -u MISMATCH_SEED -u MISMATCH_ABLATE uv run --locked --python 3.12.13 \
  python -Im qec_drift.readout_drift.evaluate --quick --tier hard --report report.json
```

Use the copied project environment created above. On macOS, `uv run --isolated --with`
can resolve NumPy in uv's archive cache, which the sandboxed solver cannot read,
even with `--link-mode copy`. A report with NumPy import errors indicates an
installation failure. A successful replay has `summary.errors` equal to zero.

The expected output is `0.5000`. The report lists eight cases, in order:
`4001`, `4004`, `4006`, `4009`, `4016`, `4017`, `4018`, `4019`.
All eight submissions are valid. The first four score 0 and the last four score 1.
Pass `--solution /path/to/solution.py` to grade a different submission.

The grader regenerates the public cases from their seeds. Kaggle distributes the
[version 1 synthetic inputs](https://www.kaggle.com/datasets/loganmann24/quantum-agent-bench-synthetic-readout/versions/1)
under CC BY 4.0.

The [original fixed replay](https://qab-replay-43dae2.pages.dev/review/43dae23fb4b5/quantum-agent-bench-readout-replay.zip)
includes `reference-outcomes.json`. If its source downloads are unavailable, use
the **0.3.0 wheel and bundled solution** above. To check more than the average,
compare `report.json` with the archive's `full_normalized_report_sha256`.
Run this in the same directory after grading. It drops only the per-case run
times and keeps the cases in order.

```sh
uv run --locked --python 3.12.13 python - <<'PY'
import hashlib
import json
from pathlib import Path

report = json.loads(Path("report.json").read_text(encoding="utf-8"))
for case in report["instances"]:
    del case["runtime_s"]
normalized = json.dumps(report, sort_keys=True, separators=(",", ":")).encode()
expected = "05f6d24013a40e3d9b5b2a98df0af3abc5563f28891c2da2c4cfb3ff68a994a0"
actual = hashlib.sha256(normalized).hexdigest()
if actual != expected:
    raise SystemExit(f"Readout report mismatch: {actual}")
print("Matched the eight archived readout cases.")
PY
```

A match verifies the recorded outputs for these eight cases. The packaged
solution and the original response have different file hashes.

See [LICENSE](../LICENSE) and [NOTICE](../NOTICE) for the software license and scope.

### Compiled decoder extensions

The grading host calls `qec_drift.agent.native.build(work)` on a fresh submission directory.
A single optional `decoder.cpp` (C++17, at most 1 MiB) produces `decoder_native.so`.
A Python decoder may load its own exports with `ctypes.CDLL("./decoder_native.so")`.
Only the build stage can launch the listed compiler helpers. It uses a separate scratch
directory with no network, submitted build scripts or user flags. The build limits are
30 seconds of wall time, 25 seconds of soft CPU time per process, 32 MiB per file and
1 GiB of address space per process on Linux. macOS needs the Command Line Tools.
The preflight tests both loading a valid extension and rejecting a private header.

For a local causal decoder replay, run the following in the dedicated environment.

```sh
uv run --locked python -m qec_drift.agent.score submission/ /path/to/reference.npz
```

This standalone runner accepts only `decoder.py` and an optional `decoder.cpp`.
Freeze any fitted parameters as constants in the submitted code. Keep the trusted
batch outside the submission directory. It contains a boolean matrix `det` and three
aligned binary columns for logical truth `obs`, ordinary matching `ordinary` and
a named comparison method `reference`. The operator must verify their common
source and shot order. Only the current detector row is sent to `decode(det)`
with shape (1, detectors). Commit one binary prediction before the next row.
Two isolated processes must give identical predictions within 300 seconds each.
An error aborts scoring. The output includes counts, error rate and paired
differences. This is a new replay protocol and leaves the original batch results intact.
