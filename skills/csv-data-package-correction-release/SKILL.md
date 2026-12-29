---
name: csv-data-package-correction-release
description: "Use when a published tabular dataset needs a corrected release with reproducible differences and consistent metadata."
---

# Release a correction to a CSV package

1. Pin the previous release, its manifest and the source revision. Identify the documented keys, units, null representation, encoding and ordering. Work in a fresh output directory.
2. Reproduce the defect with one minimal record. Correct the generator and add a regression check. Regenerate the package from the authorized inputs.
3. Compare by stable keys. Count additions, removals, changed values and duplicate keys. Separate value changes from cosmetic serialization changes. Check that unaffected columns and related tables retain their invariants.
4. Refresh the schema, data dictionary, summaries, examples and checksums. Document the affected fields, cause, revised interpretation and any downstream steps readers need to repeat. Keep sensitive record-level diffs private.
5. Unpack the proposed archive into a clean directory. Read every CSV using the documented settings and verify the manifest, key counts and sample queries.
6. Publish only when authorized. Verify the actual downloadable bytes and metadata, then link readers to the corrected release. Follow applicable privacy and retention rules for superseded files.
