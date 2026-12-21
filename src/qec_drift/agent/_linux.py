"""Trusted Linux bootstrap. Start with -I -S, before importing any candidate code.

Use a separate executable rather than preexec_fn in the multithreaded grader.
The parent passes a private setup pipe. Only an isolated process can run the target.
"""

import ctypes as c
import errno
import json
import os
import re
import sys
from pathlib import Path

# Linux uapi/linux/landlock.h. Require ABI 3 for TRUNCATE and REFER.
EXEC, WRITE, READ, LIST = 1, 2, 4, 8
REMOVE_DIR, REMOVE_FILE, MAKE_DIR, MAKE_REG = 16, 32, 128, 256
REFER, TRUNCATE = 1 << 13, 1 << 14
READ_TREE = READ | LIST
WRITE_TREE = WRITE | TRUNCATE | REMOVE_DIR | REMOVE_FILE | MAKE_DIR | MAKE_REG | REFER
HANDLED = (1 << 15) - 1


class Beneath(c.Structure):
    _pack_ = 1
    _fields_ = [("allowed_access", c.c_uint64), ("parent_fd", c.c_int)]


def checked(value):
    if value < 0:
        err = c.get_errno()
        raise OSError(err, os.strerror(err))
    return value


def filesystem(libc, cfg):
    # The supported 64-bit architectures share these three syscall numbers.
    if os.uname().machine not in {"x86_64", "aarch64"} or c.sizeof(c.c_void_p) != 8:
        raise RuntimeError("Linux sandbox supports x86_64 and aarch64 only")
    create, add, restrict = 444, 445, 446
    if checked(libc.syscall(create, 0, 0, 1)) < 3:
        raise RuntimeError("Landlock ABI 3 or newer is required")
    mask = c.c_uint64(HANDLED)
    rules = checked(libc.syscall(create, c.byref(mask), c.sizeof(mask), 0))

    def allow(name, access):
        path = Path(name)
        if not path.is_dir():
            access &= READ | WRITE | EXEC | TRUNCATE
        fd = os.open(path, os.O_PATH | os.O_CLOEXEC)
        try:
            entry = Beneath(access, fd)
            checked(libc.syscall(add, rules, 1, c.byref(entry), 0))
        finally:
            os.close(fd)

    try:
        allow(cfg["python"], READ | EXEC)
        for exe in cfg.get("tools", []):
            allow(exe, READ | EXEC)
        # execve also opens the ELF interpreter for execution. Grant exactly
        # the dynamic loader already in use, never an entire library directory.
        for line in Path("/proc/self/maps").read_text().splitlines():
            fields = line.split(maxsplit=5)
            if len(fields) == 6 and "x" in fields[1] and fields[5].startswith("/"):
                loader = Path(fields[5])
                if loader.name.startswith(("ld-linux-", "ld-musl-")) or re.fullmatch(
                    r"ld-[0-9]+(?:\.[0-9]+)+\.so", loader.name
                ):
                    allow(loader, READ | EXEC)
        for root in cfg["list"]:
            allow(root, LIST)
        for name in cfg["runtime"]:
            allow(name, READ_TREE)
        allow("/dev/null", READ | WRITE)
        allow("/dev/urandom", READ)
        for name in cfg["read"]:
            allow(name, READ_TREE)
        for name in cfg["write"]:
            allow(name, WRITE_TREE)
        checked(libc.prctl(38, 1, 0, 0, 0))  # PR_SET_NO_NEW_PRIVS
        checked(libc.syscall(restrict, rules, 0))
    finally:
        os.close(rules)


# No networking, namespace changes, session changes, cross-process memory,
# signal delivery, chmod, mount, io_uring or shared System V IPC.
ALLOW = """
read write readv writev pread64 pwrite64 close close_range open openat openat2
fstat stat lstat statx newfstatat lseek access faccessat faccessat2 getdents getdents64
readlink readlinkat mkdir mkdirat unlink unlinkat rmdir rename renameat renameat2
truncate ftruncate fstatfs statfs fcntl dup dup2 dup3 fsync fdatasync umask flock
brk mmap mprotect munmap mremap madvise msync mincore get_mempolicy
getcwd chdir fchdir getpid getppid gettid getpgrp getpgid getsid getuid getgid
geteuid getegid getgroups getresuid getresgid getrlimit getrusage sysinfo uname
sched_getaffinity sched_getscheduler sched_getparam sched_yield getcpu
rt_sigaction rt_sigreturn rt_sigprocmask rt_sigpending rt_sigsuspend sigaltstack
exit exit_group arch_prctl set_tid_address set_robust_list rseq futex futex_waitv
getrandom time gettimeofday times clock_gettime clock_getres clock_nanosleep nanosleep
pipe pipe2 eventfd eventfd2 poll ppoll select pselect6 epoll_create epoll_create1
epoll_ctl epoll_wait epoll_pwait wait4 waitid execve restart_syscall
""".split()


class Match(c.Structure):
    _fields_ = [("arg", c.c_uint), ("op", c.c_int), ("a", c.c_uint64), ("b", c.c_uint64)]


def syscalls(sec, fork):
    sec.seccomp_init.restype = c.c_void_p
    sec.seccomp_rule_add_array.argtypes = [
        c.c_void_p,
        c.c_uint32,
        c.c_int,
        c.c_uint,
        c.POINTER(Match),
    ]
    sec.seccomp_load.argtypes = [c.c_void_p]
    sec.seccomp_release.argtypes = [c.c_void_p]
    allow, error = 0x7FFF0000, 0x00050000
    ctx = sec.seccomp_init(error | errno.EPERM)
    if not ctx:
        raise RuntimeError("seccomp_init failed")

    def rule(name, action=allow, match=None):
        nr = sec.seccomp_syscall_resolve_name(name.encode("ascii"))
        if nr < 0:  # Legacy syscall missing on this architecture stays denied.
            return
        args = c.byref(match) if match is not None else None
        result = sec.seccomp_rule_add_array(ctx, action, nr, int(args is not None), args)
        if result:
            raise OSError(-result, f"seccomp rule failed for {name}")

    try:
        for name in ALLOW:
            rule(name)
        rule("clone3", error | errno.ENOSYS)  # libc can retry using the inspectable clone ABI.
        # SCMP_CMP_EQ on PID 0 limits resource queries and changes to this process.
        rule("prlimit64", match=Match(0, 4, 0, 0))
        # Terminal status and CPython close-on-exec. No arbitrary device ioctls.
        rule("ioctl", match=Match(1, 4, 0x5401, 0))  # TCGETS
        rule("ioctl", match=Match(1, 4, 0x5451, 0))  # FIOCLEX
        if fork:
            rule("fork")
            rule("vfork")
            # SCMP_CMP_MASKED_EQ. Only ordinary fork or thread flags. In particular
            # deny namespace flags, CLONE_PARENT and detached process groups.
            allowed_flags = 0xFF | 0x100 | 0x200 | 0x400 | 0x800 | 0x4000 | 0x10000
            allowed_flags |= 0x40000 | 0x80000 | 0x100000 | 0x200000 | 0x1000000
            rule("clone", match=Match(0, 7, ~allowed_flags & ((1 << 64) - 1), 0))
        result = sec.seccomp_load(ctx)
        if result:
            raise OSError(-result, "seccomp_load failed")
    finally:
        sec.seccomp_release(ctx)


def main():
    report_fd = int(sys.argv[1])
    try:
        cfg = json.loads(sys.argv[2])
        os.set_inheritable(report_fd, False)
        libc = c.CDLL(None, use_errno=True)
        sec = c.CDLL("libseccomp.so.2", use_errno=True)
        filesystem(libc, cfg)
        syscalls(sec, cfg["fork"])
        os.write(report_fd, b"ok")
        os.execv(cfg["python"], [cfg["python"], "-B", "-s", *sys.argv[3:]])
    except BaseException as exc:
        os.write(report_fd, ("setup failed: " + str(exc)).encode()[:1024])
        os._exit(125)


if __name__ == "__main__":
    main()
