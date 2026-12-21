"""Local preflight for the current host. No scheduler, model or remote service."""

from pathlib import Path
from tempfile import TemporaryDirectory

from qec_drift.agent import sandbox
from qec_drift.agent.sandbox import _hidden, run


def main():
    with TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        work = root / "work"
        work.mkdir()
        (root / "outside").write_text("not a solver input")
        hidden = {str(p) for p in _hidden() if p.is_file()}
        hidden.update(str(p / "METADATA") for p in _hidden() if p.name.endswith(".dist-info"))
        hidden = sorted(p for p in hidden if Path(p).is_file())
        if not hidden:
            raise RuntimeError("Cannot verify the benchmark installation is hidden")
        hidden.append(str(Path(sandbox.__file__).resolve()))
        for entry in _hidden():
            if entry.is_dir() and entry.name == "qec_drift":
                hidden += [str(f) for f in entry.rglob("*.py")]
        code, out = run(
            ["-"],
            work,
            45,
            fork=False,
            stdin=f"""import os, pathlib, socket
import numpy, scipy, stim, pymatching
def denied(f):
    try:
        f()
    except PermissionError:
        return
    raise RuntimeError("operation was not denied")
for file in {hidden!r}:
    denied(lambda: pathlib.Path(file).read_bytes())
denied(lambda: pathlib.Path('../outside').read_text())
denied(lambda: pathlib.Path('../other').write_text('unexpected'))
def network():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
denied(network)
denied(os.fork)
pathlib.Path('result').write_text('ok')
""",
        )
        if code or not (work / "result").is_file() or (root / "other").exists():
            raise SystemExit(f"Sandbox preflight failed ({code}) {out}")
        print("Sandbox preflight passed on this host.")


if __name__ == "__main__":
    main()
