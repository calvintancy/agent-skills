from __future__ import annotations

import importlib.util
import fcntl
import os
from pathlib import Path
import pty
import struct
import termios
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_weekly_limit.py"
SPEC = importlib.util.spec_from_file_location("check_weekly_limit", SCRIPT)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"cannot load {SCRIPT}")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class WeeklyLimitGuardTests(unittest.TestCase):
    def test_default_threshold_is_ten_percent(self) -> None:
        args = MODULE._parser().parse_args([])

        self.assertEqual(args.threshold, 10)

    def test_parses_main_limit_before_spark_allowance(self) -> None:
        text = """
        Weekly limit: [████░░░░] \x1b[22m50% left\x1b[2m
                      (resets 12:00 on 1 Jan)
        GPT-5.3-Codex-Spark limit:
        Weekly limit: [████████] 100% left
        """

        status = MODULE.parse_status_text(text)

        self.assertEqual(status.remaining_percent, 50)
        self.assertEqual(status.reset_text, "12:00 on 1 Jan")

    def test_stops_at_or_below_configured_threshold(self) -> None:
        self.assertTrue(MODULE.should_stop(10, 10))
        self.assertTrue(MODULE.should_stop(9, 10))
        self.assertFalse(MODULE.should_stop(11, 10))

    def test_missing_main_weekly_limit_fails_closed(self) -> None:
        with self.assertRaisesRegex(ValueError, "main weekly limit"):
            MODULE.parse_status_text("GPT-5.3-Codex-Spark limit: Weekly limit: 100% left")

    def test_command_waits_for_a_quiescent_prompt(self) -> None:
        prompt = "Ask Codex to do anything"
        self.assertFalse(MODULE.ready_for_command(prompt, idle_seconds=0.5))
        self.assertTrue(MODULE.ready_for_command(prompt, idle_seconds=1.0))

    def test_tui_command_and_submit_are_separate_writes(self) -> None:
        self.assertEqual(MODULE.status_keystrokes(), (b"/status", b"\r"))

    def test_tui_has_nonzero_terminal_geometry(self) -> None:
        master, slave = pty.openpty()
        try:
            MODULE.set_terminal_size(master, rows=24, columns=120)
            packed = fcntl.ioctl(master, termios.TIOCGWINSZ, b"\0" * 8)
            rows, columns, _, _ = struct.unpack("HHHH", packed)
            self.assertEqual((rows, columns), (24, 120))
        finally:
            os.close(master)
            os.close(slave)


if __name__ == "__main__":
    unittest.main()
