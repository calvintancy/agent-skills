---
name: background-agent-instant-death-relaunch
description: "Use when a background worker exits immediately with no substantive result and the assignment appears never to have started."
---

# Recover a failed background launch

Distinguish a failed launch from a fast completion, an active process or a partially executed task. Check status, elapsed time, tool activity, output artifacts and any launch error. A worker can legitimately finish some requests without tools.

- Check for a live worker and outstanding side effects before any retry. Never duplicate a deployment, publication or other external action based on an empty reply.
- Identify the first actionable error. Resolve only permitted prerequisites such as a missing working directory or an incorrect path. Preserve the assigned provider, model, effort, permissions and task boundaries.
- For a confirmed startup failure, retry within the task budget with a clear deliverable and a bounded scope. Include a record of any verified progress or existing artifacts.
- Verify that useful work began, then inspect the resulting files or evidence against the original assignment. A successful launch alone is insufficient.

If the same failure recurs, stop repeated launches and report the unavailable capability, remaining work and safe recovery point.
