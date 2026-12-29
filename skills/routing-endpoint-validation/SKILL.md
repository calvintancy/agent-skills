---
name: routing-endpoint-validation
description: "Validate how routing endpoints attach to a network. Diagnose missing destinations, implausible distances, invalid connections and ambiguous nearest-target results."
---

# Validate routing endpoints

Define arrival in terms of the requested task. Reaching a service area, a designated access point and a particular graph vertex are different success conditions. Document allowed directions, access constraints and the effective time of the query.

## Build valid attachments

1. Confirm that each target is eligible at the requested time. Review missing dates, inactive status, planned features and conflicting evidence explicitly. Deduplicate aliases without merging distinct access points.
2. Prefer verified connection points. A point representing an entire feature can be far from any legal approach. Crossing a polygon boundary alone establishes arrival only if the task defines it that way.
3. Keep fallback connections identifiable. Limit them by an explicitly justified cost or distance. Check direction, physical barriers and access permissions before accepting a nearby segment.
4. For a position partway along a directed edge, split the edge at the projected point. Preserve direction and the original cost in total. Prorate only when cost is proportional to length. Handle fixed charges separately.
5. Choose the lowest total feasible cost, including attachment and terminal costs. The closest attachment in straight-line distance may have no feasible route. Report ambiguity or missing access when the evidence is insufficient.

## Batch nearest-target queries

For nonnegative, additive costs, give each target a distinct virtual sink. Connect its admissible arrival vertices to that sink with the corresponding terminal costs. Reverse the graph and run a multi-source shortest-path search from the sinks. The distance at each original vertex is then its minimum cost to a target in the original graph.

With SciPy, use `scipy.sparse.csgraph.dijkstra` with `directed=True`, `indices` set to the virtual sinks, `min_only=True` and `return_predecessors=True` on the reversed graph. Map returned source indices back to target IDs only for finite distances. If the task requires all tied targets or a stable tie policy, check ties separately.

## Verification

Compare the batch result with explicit forward queries on a small directed graph. Include a closed target, an unreachable vertex, competing access points with different costs, a zero-cost connection and a tie. Verify each chosen path in the original direction. For spatial length alone, check against the straight-line lower bound between the actual endpoints using compatible units.
