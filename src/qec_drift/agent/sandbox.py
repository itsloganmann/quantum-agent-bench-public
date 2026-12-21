"""Run model-written Python where it can read only the Python install, the virtual environment, its
own work folder and the paths a caller names; write only in its work folder and the paths a caller
names; and use no network. The environment is clean, so no API key reaches it.

macOS uses sandbox-exec. Linux requires Landlock and a seccomp filter.
Never run a submission without the operating system protections.
"""

from __future__ import annotations

import json
import os
import selectors
import signal
import subprocess
import sys
import sysconfig
import tempfile
import time
from collections.abc import Sequence
from pathlib import Path

SANDBOX = Path("/usr/bin/sandbox-exec")

OUTPUT_LIMIT = 5000
SYSTEM_READ = (
    "/usr/lib",
    "/usr/share",
    "/System",
    "/Library/Frameworks",
    "/private/var/db/dyld",
    "/private/etc/localtime",
    "/private/var/db/timezone",
    "/dev/null",
    "/dev/urandom",
    "/dev/random",
)


def _sub(path: Path | str) -> str:
    return f"(subpath {json.dumps(str(Path(path).resolve()), ensure_ascii=False)})"


def profile(
    workdir: Path,
    read: Sequence[Path] = (),
    write: Sequence[Path] = (),
    *,
    writable_work: bool = True,
) -> str:
    base = Path(sys.base_prefix).resolve()
    venv = Path(sys.prefix).resolve()
    reads = [workdir, base, venv, *read, *SYSTEM_READ]
    writes = ["/dev/null", *write]
    if writable_work:
        writes.append(workdir)
    return "\n".join(
        [
            "(version 1)",
            "(deny default)",
            f"(allow process-exec* {_sub(base)} {_sub(venv)})",
            "(allow process-fork)",
            "(allow signal (target self))",
            "(allow sysctl-read)",
            "(allow mach-lookup)",
            "(allow ipc-posix-shm)",
            "(allow ipc-posix-sem)",
            "(allow file-read-metadata)",
            '(allow file-read* (literal "/"))',  # Python lists the root at start-up
            f"(allow file-read* {' '.join(_sub(p) for p in reads)})",
            *(f"(deny file-read* {_sub(p)})" for p in _hidden()),
            f"(allow file-write* {' '.join(_sub(p) for p in writes)})",
            "(deny network*)",
        ]
    )


def _hidden() -> list[Path]:
    """Hide the installed benchmark, wheel metadata and editable source pointers."""
    return [
        entry
        for key in ("purelib", "platlib")
        for entry in Path(sysconfig.get_path(key)).resolve().glob("*qec_drift*")
    ]


def _linux_config(work, read, write, fork, writable_work, tools=()):
    # Landlock grants are additive. Never grant the whole venv or site-packages.
    # The import finder needs to list their entries but need not open hidden files.
    roots = {Path(sysconfig.get_path(k)).resolve() for k in ("purelib", "platlib", "stdlib")}
    blocked = set(_hidden())
    runtime = {Path(sys.prefix) / "pyvenv.cfg"}
    for root in roots:
        for entry in root.iterdir():
            if entry in blocked or entry.name in {"site-packages", "dist-packages"}:
                continue
            if not entry.is_symlink() and entry.suffix != ".pth":
                runtime.add(entry)
    for name in (
        "/etc/ld.so.cache",
        "/etc/localtime",
        "/usr/share/zoneinfo",
        "/lib/x86_64-linux-gnu",
        "/lib/aarch64-linux-gnu",
        "/lib64",
    ):
        if Path(name).exists():
            runtime.add(Path(name).resolve())
    for directory in (Path(sys.base_prefix) / "lib", Path("/usr/lib"), Path("/lib")):
        runtime.update(p.resolve() for p in directory.glob("*.so*") if p.is_file())
    return json.dumps(
        {
            "python": sys.executable,
            "tools": [str(p.resolve(strict=True)) for p in tools],
            "list": sorted(map(str, roots)),
            "runtime": sorted(map(str, runtime)),
            "read": [str(work), *(str(Path(p).resolve(strict=True)) for p in read)],
            "write": [
                str(Path(p).resolve(strict=True))
                for p in ((*write, work) if writable_work else write)
            ],
            "fork": fork,
        }
    )


def _start(args, work, read, write, fork, writable_work, options, tools=()):
    writable_roots = [p.resolve(strict=True) for p in (*write, work)] if tools else []
    for tool in tools:
        program = tool.resolve(strict=True)
        if not program.is_file() or any(program.is_relative_to(root) for root in writable_roots):
            raise ValueError("Compiler tools must be outside the submission and scratch areas")
    if sys.prefix == sys.base_prefix:
        raise RuntimeError("Run the scorer in a dedicated virtual environment")
    if sys.platform == "darwin":
        if not os.access(SANDBOX, os.X_OK):
            raise RuntimeError("The macOS sandbox-exec executable is unavailable")
        policy = profile(work, read, write, writable_work=writable_work)
        for tool in tools:
            path = json.dumps(str(tool.resolve(strict=True)), ensure_ascii=False)
            policy += f"\n(allow process-exec* (literal {path}))"
        if not fork:
            policy += "\n(deny process-fork)"
        return subprocess.Popen([str(SANDBOX), "-p", policy, sys.executable, *args], **options)
    if sys.platform != "linux":
        raise RuntimeError(f"No supported sandbox on {sys.platform}")
    config = _linux_config(work, read, write, fork, writable_work, tools)
    reader, writer = os.pipe()
    try:
        bootstrap = Path(__file__).resolve().with_name("_linux.py")
        cmd = [sys.executable, "-I", "-S", "-B", str(bootstrap), str(writer), config, *args]
        try:
            proc = subprocess.Popen(cmd, pass_fds=(writer,), **options)
        finally:
            os.close(writer)
        try:
            import select

            if not select.select([reader], [], [], 10)[0]:
                raise RuntimeError("Linux sandbox setup timed out")
            status = os.read(reader, 2048)
            # The trusted helper closes this descriptor on successful exec.
            # Collect any diagnostic from a failed exec before returning.
            if status == b"ok":
                if not select.select([reader], [], [], 10)[0]:
                    raise RuntimeError("Linux sandbox exec timed out")
                status += os.read(reader, 2048)
            if status != b"ok":
                raise RuntimeError(
                    "Linux sandbox unavailable. Require Landlock ABI 3+, libseccomp.so.2 "
                    "and permission to install filters. " + status.decode(errors="replace")
                )
        except BaseException:
            _kill_session(proc.pid)
            proc.communicate()
            raise
        return proc
    finally:
        os.close(reader)


def run(
    args: Sequence[str],
    workdir: Path,
    timeout: float,
    *,
    stdin: str | None = None,
    read: Sequence[Path] = (),
    write: Sequence[Path] = (),
    fork: bool = True,
    quiet: bool = False,
    writable_work: bool = True,
    _tools: Sequence[Path] = (),
) -> tuple[int, str]:
    """Run Python with a clean environment. Return status and the end of its output."""
    work = Path(workdir).resolve(strict=True)
    threads = "2" if fork else "1"
    env = {
        "PATH": "/usr/bin:/bin",
        "HOME": str(work),
        "TMPDIR": str(work),
        "OMP_NUM_THREADS": threads,
        "OPENBLAS_NUM_THREADS": threads,
        "MKL_NUM_THREADS": threads,
        "VECLIB_MAXIMUM_THREADS": threads,
    }
    options = dict(
        cwd=work,
        env=env,
        stdin=subprocess.PIPE if stdin is not None else subprocess.DEVNULL,
        stdout=subprocess.DEVNULL if quiet else subprocess.PIPE,
        stderr=subprocess.STDOUT,
        bufsize=0,
        start_new_session=True,
    )
    tail = bytearray()
    with _start(args, work, read, write, fork, writable_work, options, _tools) as proc:
        try:
            code = _exchange(proc, stdin, timeout, tail)
        except subprocess.TimeoutExpired:
            tail.extend(f"\n[timed out after {timeout} s]".encode())
            code = 124
        finally:
            _kill_session(proc.pid)
    return code, tail.decode(errors="replace")[-OUTPUT_LIMIT:]


def _exchange(proc, stdin, timeout, tail):
    """Pump input and output together, bounding memory even when a solver floods stdout."""
    end = time.monotonic() + timeout
    data = memoryview((stdin or "").encode())
    with selectors.DefaultSelector() as pipes:
        if proc.stdout:
            pipes.register(proc.stdout, selectors.EVENT_READ)
        if proc.stdin:
            if data:
                pipes.register(proc.stdin, selectors.EVENT_WRITE)
            else:
                proc.stdin.close()
        while pipes.get_map():
            remaining = end - time.monotonic()
            if remaining <= 0:
                raise subprocess.TimeoutExpired(proc.args, timeout)
            for key, event in pipes.select(remaining):
                if event & selectors.EVENT_READ:
                    part = os.read(key.fd, 65536)
                    if part:
                        tail.extend(part)
                        del tail[: -4 * OUTPUT_LIMIT]  # UTF-8 can use four bytes per character.
                        continue
                else:
                    try:
                        data = data[os.write(key.fd, data[:4096]) :]
                        if data:
                            continue
                    except BrokenPipeError:
                        pass
                pipes.unregister(key.fileobj)
                key.fileobj.close()
    return proc.wait(timeout=max(0, end - time.monotonic()))


def _kill_session(pid: int) -> None:
    try:
        os.killpg(pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def isolated_stream(args, workdir, drive):
    """Drive a single non-forking child. The caller controls when each input is released."""
    work = Path(workdir).resolve(strict=True)
    options = dict(
        cwd=work,
        start_new_session=True,
        bufsize=0,
        env=dict(
            HOME=str(work),
            TMPDIR=str(work),
            PATH="/usr/bin:/bin",
            OPENBLAS_NUM_THREADS="1",
            OMP_NUM_THREADS="1",
            MKL_NUM_THREADS="1",
            VECLIB_MAXIMUM_THREADS="1",
        ),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    # Native plotting dependencies imported by pymatching need a disposable cache.
    # Never grant writes to the solver source, input tree or a shared temp directory.
    with tempfile.TemporaryDirectory(prefix="decoder-cache-") as tmp:
        cache = Path(tmp).resolve()
        options["env"].update(TMPDIR=str(cache), MPLCONFIGDIR=str(cache))
        with _start(args, work, [cache], [cache], False, False, options) as proc:
            try:
                return drive(proc)
            finally:
                # This profile disallows fork. Reap an exited child before signalling it.
                if proc.poll() is None:
                    proc.kill()
                proc.wait()
