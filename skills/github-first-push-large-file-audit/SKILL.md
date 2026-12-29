---
name: github-first-push-large-file-audit
description: "Use before a first GitHub push or when the remote reports an oversized file absent from the current working tree."
---

# Check the size of objects before a GitHub push

List the exact branches and tags intended for publication. A file deleted from the current tree can still be reachable through an earlier commit or another branch. Inspect their reachable blobs locally.

```sh
git rev-list --objects HEAD |
  git cat-file --batch-check='%(objecttype) %(objectsize) %(objectname) %(rest)' |
  awk '$1 == "blob" && $2 >= 50 * 1024 * 1024' |
  sort -k2,2nr
```

Replace `HEAD` with the complete set of intended refs. The example uses a review threshold in bytes. Check the destination's current limits. A blob may appear at several paths even when the listing shows only one.

Decide whether each file belongs in version control, separate artifact storage or an appropriate large-file system. Check confidentiality and rights to distribute separately from size. An ignore rule cannot remove a previously committed file.

History changes require authorization, a recoverable backup and coordination with other writers. After any approved migration, repeat the audit against the intended refs and test a fresh checkout, including the availability of required large-file content.
