---
name: statistical-table-json-api
description: "Use when a statistical portal renders tables in a browser and its public API supplies nested rows, periods and metadata."
---

# Read a statistical table from JSON

## Find the table

Start with the publisher's catalog or API documentation. Match the title, series definition, population, unit and frequency. If a public viewer loads JSON, inspect its documented data request and metadata response. Use a supported endpoint and respect access and rate limits.

## Build tidy observations

- Save the raw response and a copy of the dimension dictionary. Check error fields even when the HTTP request succeeded.
- Traverse nested rows with their parent keys. A repeated label under two parents can represent different series. Use stable codes for keys and retain display labels separately.
- Match observations to explicit period keys. Parse annual, quarterly and monthly labels separately, then sort by the parsed period. Never rely on the order of JSON properties.
- Carry units, scale factors, adjustment flags and footnotes at their actual level. Preserve the original string for suppressed, provisional or revised observations. Keep missing values distinct from zero.
- Check pagination and the expected series count. Test uniqueness of the complete dimension tuple and period. Compare one early and one recent cell against the viewer, including any scale conversion.

Deliver the table identifier, query parameters, retrieval date, revision and an explanation of missing cells.
