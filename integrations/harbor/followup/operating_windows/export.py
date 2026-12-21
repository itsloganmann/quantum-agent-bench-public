"""Package independently generated operating windows for Harbor."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from fixtures import TASKS, generate
from score import grade

HERE = Path(__file__).resolve().parent
IMAGE = "python:3.12.13-slim-bookworm"
OFFLINE = "services:\n  main:\n    network_mode: none\n"
CONFIG = """version = "1.0"
artifacts = [{{source = "/app", destination = "submission"}}]

[task]
name = "quantum-agent-bench/{task}-operating-windows-v2"

[agent]
timeout_sec = 900.0

[verifier]
environment_mode = "separate"
timeout_sec = 90.0
"""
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


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")


def export(destination, seed, names):
    destination = destination.absolute()
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destination.parent, prefix=".operating-windows-") as staging:
        root = Path(staging) / "tasks"
        rewards = {}
        for name in names:
            task = root / f"{name}-operating-windows-v2"
            env, tests, solution = (task / part for part in ("environment", "tests", "solution"))
            for part in (env, tests / "private", solution):
                part.mkdir(parents=True)
            prompt, observations, reference = generate(name, seed)
            (task / "task.toml").write_text(CONFIG.format(task=name))
            (task / "instruction.md").write_text(
                prompt + "\n\nRead /app/observations.json. Write /app/submission.json as one "
                'object with all eight window IDs. Use [option, "one short reason"] as '
                "each value. Only the outcome of the chosen option contributes to your score.\n"
            )
            (env / "Dockerfile").write_text(
                f"FROM {IMAGE}\nWORKDIR /app\nCOPY observations.json /app/observations.json\n"
            )
            (tests / "Dockerfile").write_text(
                f"FROM {IMAGE}\nCOPY verify.py score.py test.sh /tests/\n"
                "COPY private/reference.json /tests/private/reference.json\n"
                "RUN chmod 700 /tests /tests/test.sh\nWORKDIR /tests\n"
            )
            for part in (env, tests):
                (part / "docker-compose.yaml").write_text(OFFLINE)
            for filename in ("verify.py", "score.py"):
                shutil.copyfile(HERE / filename, tests / filename)
            (tests / "test.sh").write_text(TEST)
            (tests / "test.sh").chmod(0o700)
            write_json(env / "observations.json", observations)
            write_json(tests / "private/reference.json", reference)
            best = {
                key: [max(row["successes"], key=row["successes"].get), "reference"]
                for key, row in reference.items()
            }
            write_json(solution / "answer.json", best)
            (solution / "solve.sh").write_text(
                '#!/bin/sh\nset -eu\ncp "$(dirname "$0")/answer.json" /app/submission.json\n'
            )
            (solution / "solve.sh").chmod(0o700)
            rewards[name] = grade(reference, json.dumps(best))["score"]
        write_json(root / "reference-rewards.json", rewards)
        write_json(root / "scope.json", {"role": "practice", "ranked": False})
        root.rename(destination)
        destination.chmod(0o700)
    return rewards


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--seed-file", required=True, type=Path)
    parser.add_argument("--task", choices=TASKS, action="append")
    args = parser.parse_args()
    seed = args.seed_file.read_text().strip()
    if not re.fullmatch(r"[a-f0-9]{64}", seed):
        parser.error("Use a private lowercase 32-byte hexadecimal seed")
    export(args.output, f"harbor/{seed}", dict.fromkeys(args.task or TASKS))


if __name__ == "__main__":
    main()
