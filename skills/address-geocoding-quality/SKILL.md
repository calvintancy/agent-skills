---
name: address-geocoding-quality
description: "Resolve incomplete or conflicting addresses with approved reference data and report location precision, uncertainty and unmatched records."
---

# Geocode addresses with uncertainty

Determine what the downstream calculation needs. A locality can support a regional summary while a delivery or a proximity calculation may require a verified address point. Set the minimum acceptable precision before matching. Keep addresses and exact coordinates within approved data boundaries.

## Generate candidates

1. Preserve an immutable input key and the original text in the restricted workspace. Normalize a working copy. Keep postal codes as strings and retain unit suffixes and leading zeros. Apply abbreviations and address order appropriate to the source language.
2. Look up exact identifiers within their issuing area and effective period. Check uniqueness on both sides of the join. If an identifier covers multiple places, retain all candidates and their spread.
3. Match explicit address components before applying fuzzy matching. Distinguish a conflicting field from a missing one. Use name similarity to propose candidates for review, especially when two places share a name.
4. For areal matches, keep the original geometry. If a point is necessary, label it as a proxy. For a valid polygon, a representative point lies inside even when its centroid falls outside. Street interpolation needs compatible house numbering, direction and range. Flag extrapolation and discontinuities.
5. When evidence cannot distinguish candidates, return an ambiguous or unmatched status. Do not silently replace missing coordinates with zero.

## Assess each match

- Retain the selected method, evidence, reference version, spatial precision and reason for accepting or rejecting alternatives. Keep manual choices separate so a repeat run can apply and audit them.
- Measure the distance to the best independent alternative in a suitable projected coordinate system or with a geodesic distance. Two providers drawing on the same underlying register count as one source. Agreement alone supplies no calibrated error radius.
- Check for swapped axes, inconsistent coordinate systems and points outside the expected domain. For polygon assignments, distinguish an interior match, a boundary hit, multiple overlapping areas and no match. Test whether a plausible displacement changes the assigned area.

## Verify

Use authorized held-out locations to evaluate match rates, false matches and distance errors by method. Include repeated street names, partial addresses, duplicate codes and conflicting identifiers. Reconcile row counts against the input and show how many records meet the required precision. Share only the level of detail approved for the audience.
