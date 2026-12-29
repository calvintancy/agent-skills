---
name: validate-new-market-data-source
description: "Evaluate a market data feed before using it in research or historical simulations. Check field semantics, coverage, identity, time alignment and consistency against an independent source."
---

# Validate a market data source

Write a short acceptance checklist from the intended use. Include required fields, historical span, allowable latency and missingness, identifier granularity, adjustment policy and precision. Check permitted storage and reuse before retaining a sample.

## Inspect a small sample

1. Record request parameters, retrieval time, schema version, page boundaries and any revision flags. Confirm pagination by comparing overlapping requests. Reject error payloads, empty successes and silent truncation.
2. Test instrument identifiers across name changes, inactive periods and multiple venues. Verify units, currency, scaling, timestamp conventions and whether values reflect trades, quotes, estimates or adjustments.
3. Build expected observations using the relevant calendar. Distinguish closures, periods without activity and provider gaps. Count stale, duplicate, conflicting and out-of-order records. Avoid automatically filling gaps.
4. Apply field-specific checks. For a completed price bar, both opening and closing values must be between the low and high. For sizes and counts, verify the documented sign and missing-value convention. Inspect exceptions before discarding rows.
5. Reconcile representative windows to an independent source using matching definitions, intervals and units. Compare exact identifiers and times before prices. Investigate differences in rounding, adjustments, revisions and event ordering.

## Decide what the feed supports

Repeat a fixed request to measure revisions. If historical arrival times or prior vintages are unavailable, state which point-in-time claims remain unverified. Compare the full eligible universe to the delivered sample to detect survivorship bias.

Report coverage by period and field, disagreement rates, representative exceptions and approved uses. Keep a small synthetic parser fixture that covers missing fields, duplicate records, unexpected units and pagination boundaries.
