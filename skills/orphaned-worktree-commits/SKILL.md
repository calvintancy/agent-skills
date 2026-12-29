---
name: orphaned-worktree-commits
description: "Use when a local Git commit disappeared after a branch or worktree was removed and may still exist in the object database."
---

# Recover commits after worktree cleanup

Avoid garbage collection or pruning while investigating. Work in the repository that owned the worktree. Check whether another branch or remote-tracking ref already contains the change. Review linked worktrees and reflogs without modifying them.

```sh
git worktree list
git log --all --oneline --decorate
git reflog show --all
git fsck --full --no-reflogs --unreachable
```

For a known candidate, inspect `git cat-file -t "$candidate"` and `git show --stat "$candidate"` locally. Confirm the author, tree, parent chain and actual diff. Reflog gaps alone do not establish why a commit is missing. If an object is absent, check authorized backups or other copies.

When recovery is requested, preserve the verified tip under a new unused local branch with `git branch "$rescue" "$candidate"`. Compare it to the intended base with `git merge-base` and `git log --left-right`. An older fork may contain changes since superseded.

Verify the branch points to the expected object and inspect the recovered files. Keep integration and publication separate from recovery.
