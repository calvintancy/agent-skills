---
name: macos-tmp-cleaner-scratch-loss
description: "Diagnose missing files in a macOS temporary directory and plan recovery. Use when an existing scratch directory is unexpectedly empty or incomplete."
---

# Check for lost temporary files

Pause writes to the affected location. Confirm the expected path, volume, user and session. A surviving directory can contain only links or empty subdirectories. Check a specific authorized scratch directory.

```sh
du -sh "$scratch"
find "$scratch" -type f | wc -l
find "$scratch" -type l | wc -l
stat -f '%Sm %N' -t '%F %T' "$scratch"
```

Compare counts, sizes and timestamps against any existing manifest. Check for broken links, an unmounted volume, application cleanup, reboot or a changed working directory. On systems with `com.apple.tmp_cleaner`, inspect its local launch daemon plist and the referenced implementation if readable. Verify the schedule and age criteria on that machine. Directory timestamps alone cannot identify the cause.

## Recover and prevent recurrence

- Check approved backups, saved outputs, source control and durable copies of the inputs. Restore to a separate location and verify contents before resuming work.
- Regenerate reproducible files from known inputs. Keep a list of missing originals and any outputs that could only be reconstructed.
- Store work needed across sessions in an approved persistent directory. Reserve temporary storage for disposable outputs. Before a pause, confirm the checkpoint contains actual files and validate sizes or digests.
