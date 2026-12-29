---
name: offline-seed-data-shadows-live-capture
description: "Use when an import succeeds but the output unexpectedly contains fallback, demo or stale cached data."
---

# Trace data source selection

Trace a single reproducible record across acquisition, parsing, storage, merging and export. At each boundary record the input class, revision, row count, key coverage and checksum. Keep confidential values local. A successful request alone says little about which data the reader selected.

1. Inspect defaults, environment overrides, glob ordering, cache keys, fallbacks and duplicate handling. Compare the resolved read paths with actual write destinations.
2. Test in separate temporary directories with only the primary input, only the fixture, both and neither. Include one conflicting key and one disjoint key. Vary file timestamps independently of content.
3. Specify source priority explicitly. Separate fixtures and real inputs, require an explicit demo mode and fail clearly when a required input is missing or invalid. Keep provenance through any permitted merge.
4. Rebuild from a clean directory. Compare representative keys, null patterns, date coverage, duplicates and aggregate counts with the chosen source. Assert that fixture-only values cannot leak into a production build.
