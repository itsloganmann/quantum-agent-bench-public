"""Export the archived calibration probes for practice to separate Harbor containers."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from fixtures import TASKS, generate
from verify import grade

HERE = Path(__file__).resolve().parent
IMAGE = "python:3.12.13-slim-bookworm"
AGENT = f"FROM {IMAGE}\nWORKDIR /app\nCOPY observations.json /app/observations.json\n"
VERIFIER = f"""FROM {IMAGE}
COPY verify.py test.sh /tests/
COPY private/reference.json /tests/private/reference.json
RUN chmod 700 /tests /tests/test.sh
WORKDIR /tests
"""
OFFLINE = "services:\n  main:\n    network_mode: none\n"
TEST = """#!/bin/sh
set -eu
umask 077
python - <<'NETWORK'
from pathlib import Path
active = {p.parent.name for p in Path("/sys/class/net").glob("*/flags")
          if int(p.read_text(), 16) & 1}
if active != {"lo"}:
    raise SystemExit("Verifier network is active")
NETWORK
exec python /tests/verify.py /tests/private/reference.json /app/submission.json /logs/verifier
"""


def write(path, value):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed-file", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--split", choices=("development",), required=True)
    args = parser.parse_args()
    seed = args.seed_file.read_text().strip()
    if not re.fullmatch(r"[0-9a-f]{64}", seed):
        parser.error("Use a lowercase 32-byte hexadecimal seed")
    if args.output.exists() or args.output.is_symlink():
        raise FileExistsError(args.output)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    manifest = {"split": args.split, "ranked": False, "role": "archived_probe", "tasks": {}}
    with TemporaryDirectory(dir=args.output.parent, prefix=".showcase-band-") as folder:
        stage = Path(folder) / "bundle"
        stage.mkdir(mode=0o700)
        for name in TASKS:
            observations, reference = generate(name, f"{args.split}/{seed}")
            task = stage / "tasks" / name
            shutil.copytree(HERE / "tasks" / name, task)
            env, tests, oracle = task / "environment", task / "tests", task / "solution"
            for path in (env, tests / "private", oracle):
                path.mkdir(parents=True)
            (env / "Dockerfile").write_text(AGENT)
            (tests / "Dockerfile").write_text(VERIFIER)
            for path in (env, tests):
                (path / "docker-compose.yaml").write_text(OFFLINE)
            (tests / "test.sh").write_text(TEST)
            (tests / "test.sh").chmod(0o700)
            write(env / "observations.json", observations)
            write(tests / "private/reference.json", reference)
            shutil.copyfile(HERE / "verify.py", tests / "verify.py")
            known_best = {
                key: max(row["rewards"], key=row["rewards"].get)
                for key, row in reference["cases"].items()
            }
            write(oracle / "answer.json", known_best)
            (oracle / "solve.sh").write_text(
                '#!/bin/sh\nset -eu\ncp "$(dirname "$0")/answer.json" /app/submission.json\n'
            )
            (oracle / "solve.sh").chmod(0o700)
            manifest["tasks"][name] = {
                "best_observed_score": grade(reference, json.dumps(known_best))["score"],
                "empty_score": grade(reference, "{}")["score"],
                "observations_sha256": hashlib.sha256(
                    (env / "observations.json").read_bytes()
                ).hexdigest(),
                "reference_sha256": hashlib.sha256(
                    (tests / "private/reference.json").read_bytes()
                ).hexdigest(),
            }
        write(stage / "manifest.json", manifest)
        stage.rename(args.output)
    print(json.dumps({key: val["best_observed_score"] for key, val in manifest["tasks"].items()}))


if __name__ == "__main__":
    main()
