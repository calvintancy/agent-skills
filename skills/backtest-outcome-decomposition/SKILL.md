---
name: backtest-outcome-decomposition
description: "Explain why a historical simulation’s success rate and average payoff diverge. Use to separate sample changes, outcome rules, cost assumptions and uncertainty."
---

# Decompose backtest outcomes

Define the observation unit, payoff denominator, weighting, horizon, treatment of open observations and cost convention before calculating a success rate.

1. Partition completed observations into positive, zero and negative net outcomes. Report the size and weight of each group. Keep missing or incomplete outcomes visible.
2. Let `p+` and `p-` be the shares of positive and negative outcomes among all completed observations, including zeros. Let `m+` and `m-` be the corresponding mean absolute payoffs. The mean net payoff is `p+ × m+ − p- × m-`. Use zero contribution for an empty group. Verify against the directly computed mean.
3. Compare variants first on matched observation IDs. Show how outcomes migrate between groups and how payoff magnitudes change. Then reconcile additions and removals on the complete samples.
4. Repeat the decomposition for gross payoffs and reconcile the gross-to-net difference to recorded costs. Check whether changes in duration or exposure explain the comparison.
5. Report uncertainty using a resampling unit that respects overlapping or correlated observations. Separate exploratory tuning from held-out evaluation.

A toy check with outcomes `+1, +1, −3, 0` has two positives in four observations and a mean of `−0.25`. Keep individual-outcome summaries separate from cumulative portfolio performance, which depends on sizing and timing.
