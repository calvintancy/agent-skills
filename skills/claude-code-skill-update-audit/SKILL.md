---
name: claude-code-skill-update-audit
description: "Use when reviewing Claude Code skill updates, missing descriptions, duplicate plugin scopes or unexpected configuration precedence."
---

# Audit Claude Code skills and plugins

## Inventory

Identify the active configuration directory and project scope. Compare the loaded tools with local skill folders, plugin manifests and the installed plugin list. Separate local skills, package-managed installations, linked folders and marketplace plugins. Record the source and revision of each. Two providers can publish a plugin with the same command prefix.

## Review

1. Compare each managed installation with its own upstream and lock data. Identify local edits and retain a recoverable copy before changing anything. A matching entry point alone cannot validate the bundled helpers.
2. Review changed instructions, dependencies, hooks, executable files and requested permissions. Check the effect of setup scripts on custom model choices and disabled providers. For pstack, distinguish the original distribution and the community port.
3. For missing descriptions, validate frontmatter and check the client's listing budget. Inspect the loaded list after a reload. A skill can exist on disk while absent from the active scope.
4. For unexpected effort settings, inspect relevant environment overrides, settings scopes and per-agent declarations. Review only relevant keys and redact values that could contain secrets.

Apply authorized updates through the owning manager, limited to the selected packages. Check the new revision, reload the client and test discovery and a harmless invocation. Report unchanged local modifications, conflicts and any checks requiring access.


## Credit

[Lauren Tan (@poteto)](https://github.com/poteto) created [pstack](https://github.com/cursor/plugins/tree/main/pstack). [Open Pstack](https://github.com/ericlitman/open-pstack) is a separate port.
