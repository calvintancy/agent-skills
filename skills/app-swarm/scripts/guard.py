#!/usr/bin/env python3
"""Guard one foreground App Swarm or Game Swarm batch on macOS."""
import argparse
import os
from pathlib import Path
import re
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time

MIB = 1024 * 1024
GIB = 1024 * MIB
STOP = None


class Stop(Exception):
    pass


def acquire():
    import fcntl
    # A real file shared across profiles, isolated HOME directories and both skills.
    path = f"/tmp/codex-app-game-swarm-{os.getuid()}.lock"
    fd = os.open(path, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
    info = os.fstat(fd)
    if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid()
            or info.st_mode & 0o077 or info.st_nlink != 1):
        raise Stop("unsafe lock path")
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        raise Stop("another App Swarm or Game Swarm job is running")
    return fd


def probe(*cmd):
    return subprocess.check_output(cmd, text=True, timeout=2, env={**os.environ, "LC_ALL": "C"})


def snapshot(paths):
    memory, cores, pressure, swap = probe(
        "/usr/sbin/sysctl", "-n", "hw.memsize", "hw.logicalcpu",
        "kern.memorystatus_vm_pressure_level", "vm.swapusage").splitlines()
    match = re.search(r"used\s*=\s*([\d.]+)([KMGT])", swap)
    if not match or int(memory) <= 0 or int(cores) <= 0:
        raise Stop("invalid resource readings")
    used = float(match[1]) * 1024 ** ("KMGT".index(match[2]) + 1)
    return dict(memory=int(memory), cores=int(cores), pressure=int(pressure), swap=used,
                load=os.getloadavg()[0], free=[shutil.disk_usage(p).free for p in paths])


def job_usage(pid):
    # Include live descendants, even when a browser starts another process group.
    rows = []
    children = {}
    for line in probe("/bin/ps", "-axo", "pid=,ppid=,pgid=,rss=,pcpu=").splitlines():
        p, parent, group, rss, cpu = line.split()
        rows.append((int(p), int(group), int(rss) * 1024, float(cpu)))
        children.setdefault(int(parent), []).append(int(p))
    owned = {pid} | {p for p, group, _, _ in rows if group == pid}
    todo = list(owned)
    while todo:
        for p in children.get(todo.pop(), ()):
            if p not in owned:
                owned.add(p)
                todo.append(p)
    members = [(rss, cpu) for p, _, rss, cpu in rows if p in owned]
    return len(members), sum(r for r, _ in members), sum(c for _, c in members)


def evaluate(now, base, usage=(0, 0, 0), busy=0):
    count, rss, cpu = usage
    if now["pressure"] != 1:
        raise Stop("macOS memory pressure is not normal")
    if (now["swap"] >= min(base["memory"] / 4, 4 * GIB)
            or now["swap"] - base["swap"] >= 256 * MIB):
        raise Stop("swap limit reached")
    if min(now["free"]) < 8 * GIB or any(
            a - b >= GIB for a, b in zip(base["free"], now["free"])):
        raise Stop("low disk space or rapid disk growth")
    if rss >= min(base["memory"] / 6, 3 * GIB) or count > 24:
        raise Stop("job memory or process limit reached")
    if now["load"] >= 0.9 * now["cores"] or cpu > 100 * max(1, now["cores"] // 3):
        busy += 1
        if not count or busy >= 3:
            raise Stop("high system load or sustained job CPU use")
        return busy
    return 0


def request_stop(signum, frame):
    global STOP
    STOP = signum


def stop_group(child):
    # Only address the new session this guard created. Leave unrelated jobs alone.
    try:
        os.killpg(child.pid, signal.SIGTERM)
        until = time.monotonic() + 2
        while time.monotonic() < until:
            child.poll()
            os.killpg(child.pid, 0)
            time.sleep(0.05)
        os.killpg(child.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    child.wait(timeout=2)


def run(command, seconds, paths, base):
    env = os.environ.copy()
    for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS", "RAYON_NUM_THREADS",
                "CMAKE_BUILD_PARALLEL_LEVEL"):
        env[key] = "1"
    parent = os.getppid()
    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, request_stop)
    deadline = time.monotonic() + seconds
    busy = 0
    child = subprocess.Popen(command, env=env, start_new_session=True)
    try:
        while True:
            if STOP or os.getppid() != parent:
                raise Stop("interrupted or launcher exited")
            left = deadline - time.monotonic()
            if left <= 0:
                raise Stop("batch deadline reached")
            try:
                result = child.wait(timeout=min(0.75, left))
                evaluate(snapshot(paths), base, (1, 0, 0), busy)
                return result if result >= 0 else 128 - result
            except subprocess.TimeoutExpired:
                pass
            if time.monotonic() >= deadline:
                raise Stop("batch deadline reached")
            usage = job_usage(child.pid)
            if not usage[0] and child.poll() is None:
                raise Stop("lost process telemetry")
            busy = evaluate(snapshot(paths), base, usage, busy)
    finally:
        stop_group(child)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=int, default=120, help="1 to 300 per batch")
    parser.add_argument("--watch", action="append", default=[], help="additional output directory")
    parser.add_argument("action", choices=("check", "run"))
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command
    if command[:1] == ["--"]:
        command = command[1:]
    if bool(command) != (args.action == "run") or not 1 <= args.seconds <= 300:
        parser.error("use check or run -- COMMAND with a 1 to 300 second deadline")
    if sys.platform != "darwin":
        raise Stop("guard requires macOS resource telemetry")
    lock = acquire()
    try:
        paths = [Path.cwd(), tempfile.gettempdir(), *args.watch]
        base = snapshot(paths)
        evaluate(base, base)
        if not job_usage(os.getpid())[0]:
            raise Stop("missing process telemetry")
        print(f"guard: load {base['load']:.1f}/{base['cores']}, memory pressure normal, "
              f"swap {base['swap']/MIB:.0f} MiB, free disk {min(base['free'])/GIB:.1f} GiB",
              file=sys.stderr, flush=True)
        if command:
            return run(command, args.seconds, paths, base)
        return 0
    finally:
        os.close(lock)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (Stop, OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"guard: stopped: {exc}", file=sys.stderr)
        sys.exit(75)
