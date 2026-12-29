---
name: parallel-reviewers-private-copies
description: "Use when authorized reviewers need separate writable workspaces and a shared limit on expensive local computations."
---

# Isolate parallel reviewers

Define a common revision, scope, permitted inputs, output contract and verification checklist. Keep the original workspace read-only for reviewers. Give each reviewer a separate worktree or disposable copy with isolated output, cache and temporary directories. Include only approved data. Avoid copying credentials and check for symlinks and absolute paths pointing outside the copy.

Set concurrency from available memory, CPU and swap pressure. Distinguish workers from computationally expensive child jobs. The [macOS slot wrapper](scripts/heavy.sh) uses `lockf` to bound participating processes. Use one shared, private lock directory across workers on the same machine.

```sh
HEAVY_DIR="$shared_lock_dir" HEAVY_SLOTS=2 HEAVY_THREADS=1 \
  bash scripts/heavy.sh "$program" "$@"
```

Use positive limits and an existing trusted program. The wrapper treats exit status 75 as lock contention and can retry it. Exclude commands that can return that status or cause unsafe repeated side effects. On other platforms use equivalent host supervision.

Collect each review independently. Request the expected behavior, observed behavior, minimal reproduction and evidence for each finding. Recheck material findings from the pinned revision, reconcile conflicting results and verify the original stayed unchanged. Retain only the required artifacts and retire disposable copies after checking for unique work.
