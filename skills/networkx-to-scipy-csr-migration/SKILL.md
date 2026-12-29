---
name: networkx-to-scipy-csr-migration
description: "Move weighted shortest-path calculations from NetworkX to SciPy sparse matrices and verify results, memory use and latency. Handle direction, parallel edges and dynamic endpoints."
---

# Migrate weighted shortest paths to SciPy

Start with the existing graph semantics. Dijkstra assumes nonnegative costs. If costs depend on the previous edge, time or request state, define an equivalent state graph or keep that part of the algorithm separate. Record the existing policy for missing weights, ties, cutoffs and unreachable nodes.

## Build an indexed representation

Keep both directions of the node ID mapping. The example assumes finite nonnegative weights, a default weight of one and interchangeable parallel edges. It uses explicit arcs in each permitted direction.

```python
import math
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

def compile_graph(graph):
    nodes = list(graph)
    index = {node: i for i, node in enumerate(nodes)}
    costs = {}
    for u, v, attrs in graph.edges(data=True):
        weight = float(attrs.get("weight", 1))
        if not math.isfinite(weight) or weight < 0:
            raise ValueError("Invalid Dijkstra weight")
        i, j = index[u], index[v]
        costs[i, j] = min(weight, costs.get((i, j), math.inf))
        if not graph.is_directed():
            costs[j, i] = costs[i, j]
    pairs = list(costs)
    rows = [i for i, j in pairs]
    cols = [j for i, j in pairs]
    n = len(nodes)
    matrix = csr_matrix((list(costs.values()), (rows, cols)), shape=(n, n))
    return matrix, nodes, index

def distances(matrix, index, source, limit=math.inf):
    return dijkstra(matrix, directed=True, indices=index[source],
                    limit=limit, return_predecessors=True)
```

Preserve explicit zero-cost edges. Test them through the exact conversion path. For query-specific endpoints, add a virtual source row and column to a request-local matrix. Keep the shared base unchanged.

## Compare engines

- Check finite distances within an agreed tolerance and verify unreachable nodes separately. Trace predecessors only for reachable nodes, stopping at the source. Reject negative predecessor indices during traversal.
- Test disconnected vertices, directed arcs, duplicate edges, zero costs, equal alternatives and exact cutoffs. Verify the cost of each returned path. If callers depend on tie ordering, implement an explicit policy.
- Benchmark each engine in a fresh process. Report startup peak, steady memory, conversion time and query latency separately. Measure other resident structures before attributing all memory use to the graph.
