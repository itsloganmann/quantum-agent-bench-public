"""A fixed C++17 build stage, separate from the networkless prediction process."""

from __future__ import annotations

import os
import stat
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from qec_drift.agent import sandbox


def toolchain():
    if sys.platform == "darwin":
        root = Path("/Library/Developer/CommandLineTools")
        driver = root / "usr/bin/clang++"
        sdk = root / "SDKs/MacOSX.sdk"
        return [driver, "-isysroot", sdk, "-dynamiclib"], [root], [driver, root / "usr/bin/ld"]
    if sys.platform != "linux":
        raise RuntimeError("No isolated compiler on this platform")
    driver = Path("/usr/bin/g++")
    tools = [driver, Path("/usr/bin/ld"), Path("/usr/bin/as"), Path("/usr/bin/nm")]
    for name in ("cc1plus", "collect2"):
        path = subprocess.check_output(
            [driver, "-print-prog-name=" + name], cwd="/", env={"PATH": "/usr/bin:/bin"}, text=True
        ).strip()
        if (
            not Path(path).is_absolute()
            or not any(
                Path(path).resolve().is_relative_to(root)
                for root in ("/usr/lib/gcc", "/usr/libexec/gcc")
            )
            or Path(path).name != name
        ):
            raise RuntimeError("Unexpected compiler helper")
        tools.append(Path(path))
    return (
        [driver, "-shared", "-fno-use-linker-plugin"],
        [Path("/usr/include"), Path("/usr/lib/gcc")],
        tools,
    )


def build(work: Path, *, timeout: float = 30) -> bool:
    """At most one translation unit, no submitted flags, makefiles or linker scripts."""
    work = work.resolve(strict=True)
    target = work / "decoder_native.so"
    if os.path.lexists(target):
        raise ValueError("Reserved build output exists")
    source = work / "decoder.cpp"
    if not os.path.lexists(source):
        return False
    info = source.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_size > 1_048_576:
        raise ValueError("Expected a regular decoder.cpp of at most 1 MiB")
    driver, reads, programs = toolchain()
    with TemporaryDirectory(prefix="qab-native-") as tmp:
        scratch = Path(tmp).resolve()
        (scratch / "decoder.cpp").write_bytes(source.read_bytes())
        args = [str(x) for x in driver] + [
            "-std=c++17",
            "-O2",
            "-fPIC",
            "decoder.cpp",
            "-o",
            "module.so",
        ]
        body = "import os,resource\nresource.setrlimit(resource.RLIMIT_FSIZE,(33554432,33554432))\n"
        body += "resource.setrlimit(resource.RLIMIT_CPU, (25, 26))\n"
        if sys.platform == "linux":
            body += "resource.setrlimit(resource.RLIMIT_AS, (1073741824, 1073741824))\n"
        body += f"os.execv({args[0]!r},{args!r})"
        code, msg = sandbox.run(
            ["-I", "-B", "-c", body], scratch, timeout, read=reads, _tools=programs
        )
        if code:
            raise ValueError(f"Isolated compilation failed ({code}): {msg[-600:]}")
        product = scratch / "module.so"
        info = product.lstat()
        if not stat.S_ISREG(info.st_mode) or not (0 < info.st_size <= 33554432):
            raise ValueError("Invalid compiler output")
        payload = product.read_bytes()
        out = target.open("xb")
        try:
            with out:
                if out.write(payload) != len(payload):
                    raise OSError("Short write of decoder library")
        except BaseException:
            target.unlink(missing_ok=True)
            raise
    return True
