<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/brand/emula-on-dark.svg">
  <img src="site/brand/emula-on-light.svg" width="162" alt="Emula Labs">
</picture>

# Quantum Agent Bench

Can an AI agent detect drift, choose a repair and show that it worked?
Quantum Agent Bench tests these decisions in simulation and on archived quantum hardware measurements.
Executable graders check submissions on held-out cases.

[tasks/](tasks/) contains 21 standalone Harbor packages. Each has a prompt in `instruction.md`, a build in `environment/`, a reference solution in `solution/` and a grader in `tests/`.

```sh
uvx harbor==0.8.0 run -p tasks/readout-01-operating-windows-v2 -a oracle
```

These are practice cases and public examples. Of the 49 versions active at the time in the [score archive](data/audits/codex-52-task-effort-scores.csv), 27 lack complete public source and one hardware replay requires unreleased measurements. The archive also retains three retired versions.

Run `python scripts/competition_scope.py` to inspect the archive. Both remaining band probes retire from ranking. Their development exports remain available. The 18 operating windows stay available for practice. Garnet is a hardware replay and option pricing is an encoding check. The other 27 versions need review before reuse. No historical grade changes.

[Review a trajectory](docs/trajectory-review/) to trace a score back to recorded actions and grading checks. Start with the readout example or check any model and effort in the archive.

[QAB Small](https://github.com/itsloganmann/qab-small) contains separate training and evaluation cases. The [preprint](site/preprint.pdf) describes the original benchmark.

## Run the public Python grader

Use a dedicated Python 3.12 environment on macOS or Linux. The package includes the
[readout grader](envs/readout_drift/eval/harness.py), its [rubric](envs/readout_drift/eval/rubric.py),
[decoder references](src/qec_drift/decoders/) and the [sandbox](src/qec_drift/agent/sandbox.py).

```sh
uv sync --locked --python 3.12 --link-mode copy
uv run --locked python scripts/check_sandbox.py
uv run --locked python scripts/check_readout.py
```

The second check grades the same eight published examples twice. It requires the
same decisions, all rubric fields, zero errors and a score of 0.5000. See the
[Linux, Docker and Slurm instructions](docs/readout-release.md) for host requirements.

The Python source archive includes the lockfile, host checks and grader tests.
Run `uv run --locked python -m pytest -q` there to test the standalone grader.
Use a full checkout for the score archive, practice tasks and repository-wide tests.

## Software and licensing

Logan Mann and Pranav Reddy, UC Santa Barbara.
[How to cite the preprint](paper/) · [Run the site](site/README.md)

The [license](LICENSE) and [notice](NOTICE) cover the public software. The data and papers have separate terms.

## Inference support

[bf16.ai](https://bf16.ai) provided in-kind inference credits for public benchmark cases.
