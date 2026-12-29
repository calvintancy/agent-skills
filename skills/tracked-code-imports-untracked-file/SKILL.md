---
name: tracked-code-imports-untracked-file
description: "Use when code runs locally but depends on untracked helpers, ignored inputs or generated files absent from version control."
---

# Detect missing dependencies in a fresh checkout

Start from the revision that will be delivered. Inspect imports, configuration, build rules and file-opening calls. Include paths assembled at runtime, environment overrides and files read relative to the working directory.

For each candidate inside the repository, check whether it exists in the target tree and whether ignore rules explain any omission.

```sh
git ls-tree -r --name-only HEAD -- "$path"
git check-ignore -v --no-index -- "$path"
```

Classify the dependency as source, generated output, public download, restricted input or local setting. Track approved original source with its license and tests. For generated files include the generator and its prerequisites. For restricted data document the authorized acquisition and validation process. Avoid force-adding private files.

Run the documented entry point in a disposable fresh checkout without access to the original working tree, absolute paths or warm caches. Verify generated outputs and their producers in both directions. Record any manual prerequisites and distinguish fixture success from a full run.
