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
    try:
        if path.is_symlink() or not path.is_file():
            failure = "missing or nonregular submission"
        elif path.stat().st_size > 8192:
            failure = "submission exceeds 8192 bytes"
        else:
            raw = path.read_text(encoding="utf-8")
            failure = None
    except (OSError, UnicodeError):
        failure = "unreadable submission"
    if failure:
        raw = ""
    result = grade(json.loads(args.reference.read_bytes()), raw)
    if failure:
        result["submission_error"] = failure
        for row in result["cases"]:
            if "taxonomy" in row:
                row["taxonomy"][-1] = failure
    args.logs.mkdir(parents=True, exist_ok=True)
    (args.logs / "score.json").write_text(json.dumps(result, indent=2) + "\n")
    (args.logs / "reward.txt").write_text(f"{result['score']:.10f}\n")


if __name__ == "__main__":
    main()
