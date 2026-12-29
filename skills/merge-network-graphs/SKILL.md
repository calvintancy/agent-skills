---
name: merge-network-graphs
description: "Combine graphs from different sources while preserving connectivity, edge semantics and shortest-path behavior. Diagnose regressions caused by joins, duplicate edges and rounding."
---

# Merge network graphs

Start by defining the operation. A union should preserve each valid original path. A correction that removes a bad link or changes a cost can legitimately change the answer. Keep those operations separate so the comparison remains interpretable.

## Inspect and combine

- Align node identities, units, direction, cost definitions and validity periods. Namespace source identifiers until identity is established. Preserve a mapping from merged elements to input records.
- Set a rule for connecting nodes. For spatial graphs, verify that a crossing allows a transition. For logical graphs, check that the endpoint types are compatible. Keep a reason and a cost for every artificial link.
- Compare overlap in both directions. A small source can be entirely contained in a larger one that still contributes many unique edges.
- Group duplicates by their actual semantics. Preserve parallel alternatives with different permissions or incompatible tradeoffs. If two interchangeable edges differ only in cost, keep the minimum and record both sources.
- Apply consistent units and precision to original edges, connectors and terminal costs. If equal costs have a secondary ordering, specify it explicitly. An arbitrary small added penalty can change the primary answer.
- Build links to retained edges after deduplication. Check for orphan connectors that meet at a discarded feature and create a shortcut between formerly separate components. Keep absent attributes unknown unless the data contract defines a default.

## Compare behavior

For an additive merge with fixed endpoints, unchanged costs and identical constraints, shortest-path cost cannot increase. Compare per-query reachability and cost with a declared numerical tolerance. Preserve the original start and end attachments as admissible candidates. A nearer new node may be disconnected.

If a regression appears, replay the old path edge by edge. Locate the first missing transition, changed weight, or endpoint substitution. Compare unbounded and bounded results on a small fixture to separate a cutoff issue from a topology issue. Verify that the reported path cost equals the sum of its edges and terminal costs.

## Handle multiple objectives

Keep each component of a path cost available for inspection. When minimizing one cost subject to a cap on another, sweeping nonnegative weighted sums can supply candidates but may skip the constrained optimum. For an exact answer, use a method that preserves the needed nondominated labels and test against exhaustive enumeration on a small graph.

## Test

Include a disconnected new node, two equal-cost routes, directed parallel edges and a duplicate with a connector. Rebuild with the input order reversed. Classify every lost connection and unexpected shortcut before reporting aggregate gains.
