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
        from qec_drift.agent import native

        (work / "decoder.cpp").write_text(
            '#include <cmath>\nextern "C" double twice(double x){return 2*std::abs(x);}'
        )
        native.build(work)
        code, out = sandbox.run(
            [
                "-I",
                "-B",
                "-c",
                """import ctypes as c
f=c.CDLL('./decoder_native.so').twice
f.argtypes=[c.c_double]
f.restype=c.c_double
if f(-2.5)!=5: raise ValueError('bad native result')
""",
            ],
            work,
            10,
            fork=False,
            writable_work=False,
        )
        if code:
            raise SystemExit(f"Native preflight failed ({code}) {out}")
        (work / "decoder_native.so").unlink()
        header = root / "grader.hpp"
        header.write_text("int outside = 1;")
        (work / "decoder.cpp").write_text(f'#include "{header}"')
        try:
            native.build(work)
        except ValueError as exc:
            if "Isolated compilation failed" not in str(exc):
                raise
        else:
            raise SystemExit("Compiler read a forbidden header")
        print("Sandbox and C++17 preflight passed on this host.")


if __name__ == "__main__":
    main()
