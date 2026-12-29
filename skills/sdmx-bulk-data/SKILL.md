---
name: sdmx-bulk-data
description: "Use when downloading multidimensional statistics from an SDMX service or reconciling an API result with a bulk archive."
---

# Retrieve SDMX data in bulk

Discover the dataflow, its version and the referenced data structure definition. Read dimension order, codelists, time dimension and observation attributes from that definition. Confirm the service's SDMX version and supported formats.

- Request one known series over a short period. Construct the key in the declared order, preserving empty wildcard positions as required by that service. A display label may differ from the query code.
- Inspect the response content type and first records. A negotiated CSV response can include metadata columns, and an error may arrive as XML or HTML.
- Estimate the full request size. Split large queries into disjoint key groups or intervals and cache successful chunks with the query and release. Honor throttling and stop repeated failures.
- For an archived release, pin the archive and use its own code lists. Compare common observations and metadata before combining with API results. Revisions can change historical values.
- Check uniqueness on all series dimensions plus time, missing chunks, units, multipliers, flags and a known cell. Preserve the raw response and retrieval details.
