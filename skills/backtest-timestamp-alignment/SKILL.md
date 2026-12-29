---
name: backtest-timestamp-alignment
description: "Align event, availability, decision and execution timestamps in historical simulations. Use to diagnose look-ahead, timezone errors or ambiguous interval labels."
---

# Align timestamps in a backtest

Define the meaning of each timestamp before matching observations. A period label, observation time, publication time and arrival time may describe the same value at different instants.

## Normalize time

- Keep the raw timestamp and its source timezone. Translate to a common timezone for ordering while retaining the applicable local calendar for session membership.
- Explicitly handle ambiguous or nonexistent wall times, holidays, shortened sessions and overnight intervals. Quarantine records whose offset or precision cannot be established.
- Verify whether intervals are labeled by start or end and which endpoint is inclusive. Reconstruct when the final value could first be used. Confirm with adjacent observations on both sides of a boundary.
- Track publication delays and revisions. Use the version available at the decision time and separate revised-history analyses from point-in-time simulations.

## Build a causal match

1. Compute an availability time for every input. Join each decision to the latest eligible observation within its permitted age. Keep the matched source ID, availability time and staleness.
2. Resolve equal timestamps using sequence metadata. With insufficient precision, use a documented conservative ordering and measure the effect of the alternative.
3. Assert input availability precedes or coincides with the decision under that ordering. Place the order after processing latency and permit fills only on eligible observations following submission.
4. Test a release between observations, a delayed arrival, simultaneous updates, a session break and an empty window. Append future data and verify earlier decisions remain unchanged.

Deliver a short timeline for a matched and an unmatched example, plus counts for late, stale, ambiguous, revised and rejected observations. Explain which timing assumptions materially affect the result.
