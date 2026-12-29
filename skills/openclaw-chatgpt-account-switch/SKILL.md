---
name: openclaw-chatgpt-account-switch
description: "Use when an authorized account change in OpenClaw appears saved but a running service or existing session still uses the previous selection."
---

# Verify account selection in OpenClaw

Check the intended profile and scope without exposing account identifiers. Distinguish saved sign-in state, active profile selection, the gateway process and an existing conversation's runtime. Use the installed version's supported account-management commands. Keep tokens and authentication files out of logs, prompts and copied workspaces.

1. Confirm that configuration changes apply to the same profile and service instance. Record a redacted baseline and check for active work before any restart.
2. For an authorized switch, use the official sign-in or selection flow. Leave interactive credentials to the account owner. Avoid manual token copying and preserve unrelated profiles.
3. Compare status in a new session with status in the existing one. Check for a pinned route, cached worker or stale service configuration. Reload only the affected service when authorized.
4. If the client reports a protocol validation error, compare the plugin's bundled runtime with its supported server protocol. Diagnose that separately from authentication and quota.
5. Verify the active profile through a permitted status surface. Use a minimal task only when authorized. If identity is unverifiable, report that limit and avoid sending private work.
