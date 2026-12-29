---
name: openclaw-safe-update
description: "Use when reviewing or applying an authorized OpenClaw upgrade involving a gateway, plugins or an external runtime."
---

# Plan and verify an OpenClaw update

Inventory the active binary, installation method, release channel, plugin pins, runtime dependencies and service manager. Check for pending tasks before scheduling any interruption. Record a rollback plan, including whether state migrations are reversible. Keep backups of settings and state private.

- Compare the target release with the official package source and release notes. Inspect the actual plugin dependency constraints. A newer global CLI may have no effect on an embedded runtime.
- Check supported protocol versions and error types at each boundary. A validation failure while parsing a response can hide an earlier upstream error. Review relevant redacted logs in time order.
- Identify locally modified files, pinned plugins, custom routing and hooks. Review changes to access and configuration before running setup or migrations.
- Use the deployment's supported update path. Apply only authorized changes. Restart affected services through their manager when appropriate. Never run competing gateway instances against the same writable state.

Check the version served by the running process, plugin loading, health and the original failing operation with a small authorized test. If a rollback is needed, check state compatibility first. Report any unresolved migration or service interruption.
