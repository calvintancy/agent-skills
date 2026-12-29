---
name: spatial-feature-audit
description: "Audit a distance, proximity or coverage variable derived from spatial data. Use when geocoding, point matching, historical availability or coordinate systems could change an analysis."
---

# Audit a spatial feature

Write the measurement rule before running the join. Specify the observation key, reference geometry, eligibility rule, distance metric, units, time of observation and boundary inclusion. Decide whether distance means straight-line, path length or travel time. A polygon's centroid, its edge and its nearest interior point give different answers.

## Check inputs

- Preserve source coordinates and stable IDs. Count missing points, repeated IDs, zero pairs, implausible ranges and latitude/longitude swaps. Check each layer against its declared coordinate system and known extent.
- For planar distance, transform both layers into the same suitable projected coordinate system and verify its units. For wide extents use an appropriate geodesic calculation. Avoid treating angular degrees as meters.
- Use each feature's validity interval if eligibility varies over time. Keep the observation date, source release date and feature validity dates separate. Record gaps in historical coverage.
- Audit location accuracy at the scale of the proposed thresholds. If plausible coordinate error crosses a boundary, flag the classification for sensitivity analysis.

## Test the join

1. Filter candidates by eligibility before searching for the nearest. Decide how to handle ties and duplicate geometry. Preserve unmatched observations with an explicit reason.
2. Recompute distances by exhaustive comparison for a small sample. Include an exact match, a boundary case, two equidistant candidates and a nearer ineligible candidate.
3. For a toy planar check, the distance from `(0, 0)` to `(3, 4)` is five coordinate units. Verify equality at the threshold and test both sides.
4. Join results back by key. Reconcile row counts, match rates, distance quantiles, threshold counts and changed assignments by coverage quality.

Deliver a measurement definition, a table of exceptions and the effect of plausible alternative definitions. Distinguish unknown coverage from a verified absence of nearby features.
