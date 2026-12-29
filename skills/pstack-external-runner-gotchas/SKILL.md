---
name: pstack-external-runner-gotchas
description: "Use when an Open Pstack runner fails to start, a requested model is unavailable or a required check cannot run in its environment."
---

# Diagnose Open Pstack runner failures

Identify the active plugin, its version and the configured role. Inspect the launch status and first error. Keep secrets, prompts and local paths out of shared logs.

- **Process never starts.** Check the runner's interpreter line and dependencies in the actual execution environment. For a Bun entry point, verify that the launcher can resolve `bun` on its PATH. Exit 127 can indicate a missing executable.
- **Workspace rejected.** Check the requested working directory and workspace permissions. Report any trust requirement to the owner and preserve security settings.
- **Model unavailable.** Compare the requested route and effort to the active configuration. Authentication success alone cannot establish model availability. Report what the provider confirmed. Keep disabled routes disabled.
- **Browser launch fails.** Distinguish missing browser binaries, process restrictions and a page crash. Run permitted static or unit checks. When authorized, use a browser-capable environment to complete the interaction check. Label outstanding checks clearly.
- **Update changes behavior.** Compare the installed revision and configuration format with the selected upstream release. Review setup scripts for changes to provider probes, hooks and role assignments before an authorized update.

Verify with a bounded permitted task and inspect its output. A process starting successfully establishes only that the launch issue is resolved.


## Credit

[Lauren Tan (@poteto)](https://github.com/poteto) created [pstack](https://github.com/cursor/plugins/tree/main/pstack). [Open Pstack](https://github.com/ericlitman/open-pstack) is a separate port.
