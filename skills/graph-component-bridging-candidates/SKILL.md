---
name: graph-component-bridging-candidates
description: "Find low-cost paths between disconnected graph components and rank additions by marginal benefit. Use when nearest-source searches miss alternatives or candidate rankings change after each addition."
---

# Evaluate links between graph components

Start with a fixed graph, a set of permissible additional edges with nonnegative costs, and a definition of benefit. Decide whether a proposed path can pass through a third component and whether every pair needs a candidate. A nearest-source search retains just the winning label at each vertex. It can discard valid alternatives.

## Enumerate direct connections

For paths that stop on entering another component, construct an auxiliary directed graph.

1. Treat each original component vertex as a sink. Retain permissible arcs leaving intermediate vertices. For undirected edges, consider both directions separately.
2. Create a virtual source per component. Redirect every permissible arc leaving that component to start at its virtual source. Retain the original endpoint for path reconstruction.
3. Keep the cheapest equivalent arc per ordered pair before constructing a sparse matrix. Standard coordinate-to-CSR conversion can sum duplicates. Retain separate alternatives if they carry distinct constraints.
4. Run bounded searches from batches of virtual sources. Keep one result row per source.

```python
from scipy.sparse.csgraph import dijkstra

def search_batch(matrix, sources, cost_limit):
    return dijkstra(matrix, directed=True, indices=list(sources),
                    return_predecessors=True, limit=cost_limit)
```

For each row, choose the cheapest reachable vertex of each other component. Follow predecessors back to the virtual source and restore the first endpoint. Resolve equal costs with a documented tie rule. Check a small graph by exhaustive enumeration.

## Evaluate the next addition

For a single undirected edge joining u and v at cost w, let d be the old distance to the closest target and D the old pairwise distance. Then

```text
new(x) = min(d(x), D(x,u) + w + d(v), D(x,v) + w + d(u))
```

For a chain with accessible intermediate vertices, evaluate the whole change. Compare absolute benefit and benefit per incremental cost as appropriate. Handle free links separately.

Recompute marginal gains after each choice. A link can make another link more valuable, invalidating a cached upper bound. Test optimized ranking against full rescoring. Replay selected edges in order and check the actual gains. Include a case where two additions help only together. A greedy method can overlook such combinations.
