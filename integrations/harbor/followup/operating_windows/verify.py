"""Write a Harbor verifier score for a submitted operating-window policy."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from score import grade


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("submission", type=Path)
    parser.add_argument("logs", type=Path)
    args = parser.parse_args()
    path = args.submission
    raw = ""
    try:
        if not path.is_symlink() and path.is_file() and path.stat().st_size <= 8192:
            raw = path.read_text()
    except (OSError, UnicodeError):
        pass
    result = grade(json.loads(args.reference.read_bytes()), raw)
    args.logs.mkdir(parents=True, exist_ok=True)
    (args.logs / "score.json").write_text(json.dumps(result, indent=2) + "\n")
    (args.logs / "reward.txt").write_text(f"{result['score']:.10f}\n")


if __name__ == "__main__":
    main()
