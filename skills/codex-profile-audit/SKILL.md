---
name: codex-profile-audit
description: "Review Codex profile policy, installed skills, plugin hooks and model routing against a user-approved baseline."
---

# Codex profile audit

Resolve the active profile from the session and user instructions. A shell's CODEX_HOME may differ. If there are multiple profiles, compare each with its own reviewed baseline. Do not publish local configuration, account identifiers, environment dumps, logs or paths.

## Read-only audit

1. Inventory standalone skills under the profile’s skills directory and shared agent roots. Record names, versions, duplicates, symlinks, discovery overrides and invalid metadata. Keep bundled system skills separate.
2. Compare on-disk plugin manifests to the client's loaded skills, hooks and plugin versions. If runtime data is unavailable, mark that comparison unverified. A cached copy alone cannot establish activation.
3. Review explicit-only policies separately from discovery. Inspect changed plugin hooks before enabling them. If pstack is used, compare the active model sheet with the profile’s instructions and the installed routing rules. Preserve provider limits and custom efforts. Do not probe disabled providers.
4. Trace model choices through worker definitions, helper scripts, retries and fallback rules. Distinguish actual assignments from historical examples, provider support code and test fixtures. For an Astra profile, check `gpt-6.3-astra` at `xhigh` for routine work and `max` for serious tasks. Check Claude assignments separately. Verify that former Grok roles use the permitted Codex route if the user requested that migration. Compare the requested arguments with the available model catalog and distinguish those checks from a completed run.
5. Report deviations with local evidence, scope, and suggested fixes. Never promote a changed live state into the expected baseline automatically.

## Authorized updates

Preserve a rollback copy before making scoped changes. Keep secrets private. Leave vendor caches and system skills under their own package managers. Verify the modified configuration, restart or reload the appropriate client when authorized, then compare the inventory again. Report what changed and any remaining uncertainty.

## Credit

[Lauren Tan (@poteto)](https://github.com/poteto) created [pstack](https://github.com/cursor/plugins/tree/main/pstack). [Open Pstack](https://github.com/ericlitman/open-pstack) is a separate port.
