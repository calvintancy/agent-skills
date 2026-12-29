---
name: backtest-execution-resolution
description: "Assess historical order fills when signals and executions use different time resolutions, or when a price bar allows several possible event sequences."
---

# Audit historical execution resolution

Model decisions and fills on separate clocks. A signal can depend on a completed interval even if an order needs finer data for execution.

## Specify the rules

Record when each input becomes observable, the earliest permitted order time, latency assumptions, order type, eligible sessions, expiry, partial-fill policy and the data used for pricing. State whether observations represent transactions, quotes or interval summaries.

1. Generate orders from information available by decision time. Freeze their IDs and parameters before comparing execution models.
2. Replay eligible observations in timestamp order. Activate dependent orders only after their prerequisites fill. Keep filled, cancelled, expired, unresolved and still-open orders separate.
3. If an interval spans multiple triggers, its high and low alone cannot establish their order. Flag ambiguity when entry and a subsequent condition could both occur within the same interval.
4. Resolve ambiguity with finer observations where available. When they still allow multiple outcomes, report the range across plausible sequences and the unresolved count. Avoid assuming a favorable ordering.
5. Check gaps, stale prices, liquidity and side-specific quotes. An observed trade at a limit price does not guarantee a fill. Apply the recorded transaction-cost model once per charge.

## Verify the comparison

Use toy paths with identical summaries and reversed trigger order. Test a jump past a trigger, an unfilled order at expiry and a missing observation. Hold the decision stream fixed for a comparison of resolution alone. If fills influence future decisions, also replay the full stateful model and label that result separately.

Report the sample with complete coverage, ambiguous cases, changes in fill timing and price, and the resulting sensitivity of aggregate outcomes.
