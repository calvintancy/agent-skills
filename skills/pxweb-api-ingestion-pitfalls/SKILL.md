---
name: pxweb-api-ingestion-pitfalls
description: "Use when querying a PxWeb endpoint, decoding JSON-stat observations or debugging empty or misaligned multidimensional tables."
---

# Ingest a PxWeb table

Get the table metadata first. Read each variable code, its value codes and labels, time indicator and elimination rule. Preserve leading zeros. Build a minimal query for one known cell using the version's documented filter format. Add dimensions one at a time and check the server's cell limit before expanding the request.

For JSON-stat 2, decode bytes using the declared encoding, handling a UTF-8 BOM where present. Check the response class. Use `id` and `size` to order dimensions. Reconstruct category order from `category.index` whether it is an array or a code-to-position mapping. Labels are for display.

For zero-based positions, compute a flat index using the last dimension as the fastest varying one.

```python
flat = 0
for pos, size in zip(positions, sizes, strict=True):
    if not 0 <= pos < size:
        raise ValueError("invalid category position")
    flat = flat * size + pos
value = values.get(str(flat)) if isinstance(values, dict) else values[flat]
```

Handle status flags and sparse missing cells explicitly. Parse time labels by frequency. Validate corner cells from different slices against the portal and confirm that no keys overlap or vanish at chunk boundaries.
