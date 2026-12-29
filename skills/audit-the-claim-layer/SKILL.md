---
name: audit-the-claim-layer
description: "Audit statements in reports, documentation or research summaries against their underlying evidence. Use when a conclusion may exceed the scope of a check or reuse stale results."
---

# Audit the claims in a report

Extract the strongest factual statements from titles, summaries, charts, tables and conclusions. Split compound claims into separately checkable assertions. Include statements about completeness, absence, causation, novelty and successful verification.

## Build a claim ledger

| Claim | Scope and denominator | Supporting evidence | Independent check | Verdict | Revision |
|---|---|---|---|---|---|
| All cases passed | All expected IDs | Results by ID | Compare expected and observed ID sets | Pending | State counts and exclusions |

1. Define what would make each assertion false. Identify the population, time range, measurement, comparison and threshold actually claimed.
2. Trace the displayed value to its generating input, transformation and run. Check labels, signs, units, normalization, sample changes and rounding.
3. Identify shared dependencies. Two reports generated from the same cached table provide one source of evidence. A consistency check establishes agreement only among the objects it examined.
4. Challenge completeness claims with empty inputs, missing groups, skipped checks, stale versions and duplicate IDs. For an absence claim, record what the search could have detected.
5. Test whether the conclusion survives a plausible alternative interpretation. Separate descriptive findings, causal interpretations and extrapolations.

Use **supported**, **qualified**, **contradicted** or **unverified**. Preserve unresolved disagreement and specify what evidence would resolve it. Update repeated claims consistently when editing is in scope. In review-only work, provide exact proposed replacements and their locations.
