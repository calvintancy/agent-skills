---
name: strict-process-monitor-false-kills-macos
description: "Use when a supervised job stops unexpectedly and the monitor reports a sampling timeout, missing process or resource limit."
---

# Diagnose macOS process monitor failures

Preserve the first supervisor event, process identity, timestamp, exit status and final output. A missing completion signal can be a consequence of termination. Compare the event timeline with host load, memory pressure and swap activity.

- Check a trusted sampling helper with a harmless local test process. Measure cold and warm startup independently. Check permissions and distinguish a monitor timeout from a limit actually exceeded.
- Account for short-lived children that exit between process enumeration and thread inspection. Confirm the process identity and start time before interpreting missing samples. Keep unknown observations distinct from measured zero.
- Inspect the metric the policy actually specifies. A thread count, a momentary increase in CPU time and sustained parallel computation measure different things.
- Reproduce with a small controlled workload. Vary one factor, such as concurrency, and record the monitor's own latency. Reduce load when the host is under pressure.

Keep all required controls active. For any authorized monitor change, verify that a compliant fixture finishes, a deliberate limit violation still fails and missing telemetry receives the policy's required treatment. Report the remaining uncertainty when evidence is incomplete.
