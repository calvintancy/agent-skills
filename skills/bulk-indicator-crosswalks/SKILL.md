---
name: bulk-indicator-crosswalks
description: "Use when matching series across statistical catalogs, changing code lists or different release vintages."
---

# Harmonize bulk indicators

## Define a match

Match concepts before matching labels. Make a comparison table with the population, denominator, measurement method, classification revision, unit, seasonal adjustment, frequency and reference period. Any unresolved difference belongs in the output.

## Acquire and align

1. Fetch the catalogs and code lists for the same releases as the observations. Keep codes as strings. Check for byte-order marks, compression, localized labels and column delimiters before parsing.
2. Filter a small slice using exact dimension codes. Inspect the full key, including totals and subgroups. Do not aggregate a total together with its components.
3. Build a versioned crosswalk with source key, target key, validity interval, relationship and rationale. Reject unplanned many-to-many joins. Where classifications split or merge, use an approved aggregation rule or mark the interval incomparable.
4. Parse flags separately from values. Treat breaks, suppressed observations and provisional estimates explicitly. Apply unit conversions once and check a hand-computed example.
5. Compare overlap counts, unmatched keys and large differences before and after harmonization. Report the sample lost to the match and retain both source values for audit.
