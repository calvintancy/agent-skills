---
name: git-noninteractive-partial-staging
description: "Stage only some hunks of a file without git add -p (agent shells, CI, no TTY). Use when one file mixes changes for two commits, or interactive git flags are refused. Filters git diff -U0 into git apply --cached --unidiff-zero."
---

# Non-interactive partial staging

## Problem
`git add -p` needs a terminal. Without it, a file that mixes two logical changes gets committed
whole, or people fall back to stashing or hand-copying files, which is error-prone.

## Solution
1. Look at the zero-context hunks: `git --no-pager diff -U0 -- <file> | grep -n '^@@'`.
   With `-U0`, changes separated by even one unchanged line become separate hunks.
2. Stage the hunks whose text matches a regex:
   `python3 -I scripts/stage_hunks.py <file> '<regex>'` (prints "staged N of M hunks").
   It runs `git diff -U0`, splits on `^@@ `, keeps matching hunks with the file header, and
   pipes them to `git apply --cached --unidiff-zero -`.
3. `git diff --cached --stat` to confirm, commit, then stage the rest of the file normally
   (`git add <file>`) for the next commit.
4. If two changes sit on adjacent lines they share a hunk: split by editing instead
   (write the intermediate version, `git add`, commit, restore the final version).

## Verification
- `git diff --cached` shows only the intended lines before each commit.
- After the last commit, `git status --short` is empty and the final tree equals the
  original working tree (build/tests pass on the tip).

Review any pre-existing staged changes separately. Keep unrelated work intact. When a formatter rewrites an entire file, isolate the meaningful edit before selecting hunks.
