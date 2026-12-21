"""Exercise the real process boundary with invented files and no model calls."""

import sys
from pathlib import Path

import pytest

from qec_drift.agent import sandbox


def test_restrict_files_network_and_child_environment(tmp_path, monkeypatch):
    monkeypatch.setenv("QAB_PRIVATE", "unavailable")
    root = tmp_path / 'inside "quoted" work'
    root.mkdir()
    (tmp_path / "private").write_text("do not expose")
    (root / "redirect").symlink_to(tmp_path / "private")
    program = """import socket, os, pathlib
def check(fn):
    try:
        fn()
    except PermissionError:
        return
    raise AssertionError("outside access succeeded")
assert "QAB_PRIVATE" not in os.environ
p = pathlib.Path
def bind():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
check(bind)
check(lambda: p('../private').read_text())
check(lambda: p('redirect').read_text())
check(lambda: p('../private').write_text("changed"))
p("answer").write_text("ok")
"""
    code, out = sandbox.run(["-"], root, 10, stdin=program)
    assert code == 0, out
    assert (root / "answer").read_text() == "ok"
    assert (tmp_path / "private").read_text() == "do not expose"


def test_explicit_read_write_and_no_fork(tmp_path):
    work = tmp_path / "work"
    work.mkdir()
    source = tmp_path / "input"
    source.write_text("authorized")
    results = tmp_path / "out"
    results.mkdir()
    prog = """import os
from pathlib import Path
try: os.fork()
except PermissionError: pass
else: raise AssertionError("fork succeeded")
data = Path('../input').read_text()
try: Path('../input').write_text("changed")
except PermissionError: pass
else: raise AssertionError("input writable")
Path('../out/prediction').write_text(data)
"""
    code, out = sandbox.run(["-"], work, 10, stdin=prog, read=[source], write=[results], fork=False)
    assert code == 0, out
    assert (results / "prediction").read_text() == "authorized"


def test_installed_benchmark_invisible(tmp_path):
    hidden = {str(Path(sandbox.__file__).resolve()), *(str(p) for p in sandbox._hidden())}
    assert len(hidden) > 1
    prog = f"""from pathlib import Path
for path in {sorted(hidden)!r}:
    p=Path(path)
    try:
        if p.is_dir():
            # Some kernels permit directory listing but never opening the contents.
            for f in p.rglob('*'):
                if f.is_file():
                    f.read_bytes()
                    raise AssertionError("benchmark metadata visible")
        else:
            p.read_bytes()
            raise AssertionError("benchmark code visible")
    except PermissionError: pass
"""
    code, out = sandbox.run(["-"], tmp_path, 10, stdin=prog)
    assert code == 0, out


def test_cleanup_and_timeout(tmp_path):
    code, out = sandbox.run(["-"], tmp_path, 0.5, stdin="import time; time.sleep(30)")
    assert code == 124 and "timed out" in out


def test_unknown_platform_does_not_execute(tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "platform", "unknown")
    with pytest.raises(RuntimeError, match="No supported sandbox"):
        sandbox.run(["-c", "open('ran','w')"], tmp_path, 5)
    assert not (tmp_path / "ran").exists()


@pytest.mark.skipif(sys.platform != "linux", reason="Linux bootstrap")
def test_missing_bootstrap_is_not_a_score(tmp_path, monkeypatch):
    monkeypatch.setattr(sandbox, "__file__", str(tmp_path / "not-installed" / "sandbox.py"))
    with pytest.raises(RuntimeError, match="Linux sandbox unavailable"):
        sandbox.run(["-c", "open('ran','w')"], tmp_path, 5)
    assert not (tmp_path / "ran").exists()


def test_python_child_and_language_stack(tmp_path):
    script = tmp_path / "worker.py"
    script.write_text("""import subprocess, sys, numpy, scipy.optimize, pymatching, stim
p = subprocess.run([sys.executable, '-c', 'print(12)'], capture_output=True)
assert p.returncode == 0 and p.stdout.strip() == b'12', p.stderr
print('ready')
""")
    code, out = sandbox.run(["worker.py"], tmp_path, 60)
    assert code == 0 and "ready" in out, out
