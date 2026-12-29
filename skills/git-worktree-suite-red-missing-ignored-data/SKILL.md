---
name: git-worktree-suite-red-missing-ignored-data
description: "Diagnose a test suite that fails in bulk inside a git worktree but passes in the main checkout. Use for many fixture or setup errors (FileNotFoundError on data/, KeyError on a path variable): git-ignored files don't exist in a worktree."
---

# Worktree suite red from missing gitignored data

## Problem
`git worktree add` gives a clean tree of tracked files only. Suites that read
gitignored data via relative paths (cwd-based) fail en masse in the worktree
while passing in the primary checkout — and the failure looks like real
breakage.

## Solution
1. Group the red summary by exception, not by count: one dominant setup-stage
   exception (data-unavailable / FileNotFoundError on a data path) = smoking gun.
2. Point the suite at authorized, read-only fixtures with the project’s data path setting, or make an isolated copy. Rerun the failing tests.
3. Attribute what remains with a three-tree bisection:
   - branch worktree (base+branch), clean BASE worktree (`git worktree add -d
     tmp <base>`; `uv sync --all-groups` — bare `uv run` may lack pytest),
     and the primary checkout (base+uncommitted WIP).
   - Failing at base too → pre-existing. Passing at base, failing on branch →
     the branch's regression. Failing at base, passing in primary → the
     uncommitted WIP is an unpreserved FIX SET — flag it for commit.
4. Capture long runs to a private log so the full failure list is available.

## Verification
Compare the failure sets with the same inputs and dependencies across all three checkouts.
