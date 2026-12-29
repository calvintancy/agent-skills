---
name: prove-pipeline-rebuild-byte-identical
description: "Verify whether a pipeline rebuilds the complete output set byte for byte. Use to isolate hidden inputs, stale artifacts, nondeterministic serialization and genuine value changes."
---

# Verify a byte-identical rebuild

Define the expected generated files before running anything. Separate source inputs, required external artifacts, handwritten content and generated intermediates. Freeze a read-only reference snapshot so concurrent writes cannot alter the comparison.

## Isolate the run

1. Create a new scratch tree with the declared source and inputs only. Avoid copying cached outputs into it. Recreate the runtime from pinned dependencies where possible.
2. Inspect resolved paths, symlinks, hard links, environment variables and caches. Ensure writes cannot reach the reference tree. Confirm that no output path resolves to the same file in both trees.
3. Record input hashes, commands, dependency versions, locale, time zone, thread settings, random seeds and relevant configuration. Limit external reads to declared authorized sources.
4. Run in the empty output location. Capture each stage's exit status, logs and file inventory. Check that required artifacts are newly produced. Label any stage relying on previously generated files as a partial rebuild.

## Compare

Build a sorted inventory of relative paths, byte sizes and content hashes for each tree. Reject empty or incomplete inventories. Report missing and extra paths before comparing matching ones. For a single pair use `cmp` or an equivalent binary comparator. Confirm the reference snapshot did not change.

For differing files, locate the earliest divergent intermediate. Inspect archive members, ordering, metadata, timestamps, generated IDs, rounding and run-dependent text. Compare structured data by stable key, including types, missing masks and row order when meaningful. List every exclusion used for a secondary normalized comparison.

Report byte equality and semantic equality separately. Identical values with different metadata still fail a byte-equality requirement. A second execution that succeeds only when prior files exist suggests a hidden dependency. Retain the minimal evidence permitted and clean up temporary data according to its handling rules.
