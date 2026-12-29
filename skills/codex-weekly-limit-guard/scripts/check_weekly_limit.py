#!/usr/bin/env python3
"""Query the authenticated Codex TUI for the main weekly allowance."""

from __future__ import annotations

import argparse
import fcntl
import json
import os
from pathlib import Path
import pty
import re
import select
import struct
import subprocess
import termios
import time
from typing import NamedTuple, Optional


ANSI = re.compile(r"\x1b(?:\][^\x07]*(?:\x07|\x1b\\)|\[[0-?]*[ -/]*[@-~])")
MAIN_LIMIT = re.compile(
    r"Weekly limit:\s*(?:\[[^\]]*\]\s*)?(\d+)% left",
    re.IGNORECASE,
)
RESET = re.compile(r"\(resets\s+([^\r\n\)]+)\)", re.IGNORECASE)
SPARK_HEADER = re.compile(r"GPT-[^\r\n]*Spark limit:", re.IGNORECASE)


class WeeklyStatus(NamedTuple):
    remaining_percent: int
    reset_text: Optional[str]


def _plain(value: str) -> str:
    return ANSI.sub("", value).replace("\x00", "")


def parse_status_text(value: str) -> WeeklyStatus:
    plain = _plain(value)
    spark = SPARK_HEADER.search(plain)
    main_panel = plain[: spark.start()] if spark else plain
    matches = list(MAIN_LIMIT.finditer(main_panel))
    if not matches:
        raise ValueError("main weekly limit not found in Codex /status output")
    match = matches[-1]
    remaining = int(match.group(1))
    if not 0 <= remaining <= 100:
        raise ValueError("main weekly limit is outside 0..100")
    reset_match = RESET.search(main_panel, match.end())
    return WeeklyStatus(
        remaining_percent=remaining,
        reset_text=reset_match.group(1).strip() if reset_match else None,
    )


def should_stop(remaining_percent: int, threshold_percent: int) -> bool:
    if not 0 <= threshold_percent <= 100:
        raise ValueError("threshold must be inside 0..100")
    return remaining_percent <= threshold_percent


def ready_for_command(value: str, idle_seconds: float) -> bool:
    return "Ask Codex to do anything" in _plain(value) and idle_seconds >= 1.0


def status_keystrokes() -> tuple[bytes, bytes]:
    return (b"/status", b"\r")


def set_terminal_size(file_descriptor: int, rows: int, columns: int) -> None:
    packed = struct.pack("HHHH", rows, columns, 0, 0)
    fcntl.ioctl(file_descriptor, termios.TIOCSWINSZ, packed)


def _read_until_ready(master: int, deadline: float) -> bytes:
    chunks = []
    last_output = time.monotonic()
    while time.monotonic() < deadline:
        ready, _, _ = select.select([master], [], [], 0.25)
        if not ready:
            text = b"".join(chunks).decode("utf-8", errors="replace")
            if ready_for_command(text, time.monotonic() - last_output):
                break
            continue
        try:
            chunk = os.read(master, 65536)
        except OSError:
            break
        if not chunk:
            break
        chunks.append(chunk)
        last_output = time.monotonic()
    return b"".join(chunks)


def query_codex_status(timeout_seconds: float) -> tuple[WeeklyStatus, str]:
    master, slave = pty.openpty()
    set_terminal_size(slave, rows=24, columns=120)
    process = subprocess.Popen(
        ["codex", "--no-alt-screen", "-s", "read-only", "-a", "never"],
        stdin=slave,
        stdout=slave,
        stderr=slave,
        close_fds=True,
    )
    os.close(slave)
    captured = bytearray()
    deadline = time.monotonic() + timeout_seconds
    try:
        captured.extend(_read_until_ready(master, deadline))
        command, submit = status_keystrokes()
        os.write(master, command)
        time.sleep(1.0)
        os.write(master, submit)
        while time.monotonic() < deadline:
            ready, _, _ = select.select([master], [], [], 0.25)
            if not ready:
                continue
            try:
                chunk = os.read(master, 65536)
            except OSError:
                break
            if not chunk:
                break
            captured.extend(chunk)
            text = captured.decode("utf-8", errors="replace")
            try:
                status = parse_status_text(text)
            except ValueError:
                continue
            return status, text
        raise TimeoutError("Codex /status did not expose the main weekly limit")
    finally:
        if process.poll() is None:
            try:
                os.write(master, b"\x03")
            except OSError:
                pass
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.terminate()
                process.wait(timeout=3)
        os.close(master)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threshold", type=int, default=10)
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--input", type=Path)
    return parser


def main() -> int:
    args = _parser().parse_args()
    try:
        if args.input:
            status = parse_status_text(args.input.read_text(encoding="utf-8"))
            source = str(args.input)
        else:
            status, _ = query_codex_status(args.timeout)
            source = "authenticated-codex-cli-/status"
        stop = should_stop(status.remaining_percent, args.threshold)
        payload = {
            "remaining_percent": status.remaining_percent,
            "reset_text": status.reset_text,
            "source": source,
            "stop": stop,
            "threshold_percent": args.threshold,
        }
        print(json.dumps(payload, sort_keys=True, separators=(",", ":")))
        return 10 if stop else 0
    except (OSError, RuntimeError, TimeoutError, ValueError) as error:
        print(
            json.dumps(
                {"error": str(error), "stop": True, "threshold_percent": args.threshold},
                sort_keys=True,
                separators=(",", ":"),
            )
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
