---
name: overpass-api-silent-failures
description: "Validate OpenStreetMap Overpass JSON responses before caching or interpreting them. Identify incomplete results, misleading empty arrays and outdated snapshots."
---

# Validate Overpass responses

An HTTP success status can accompany HTML, an interrupted query or a stale snapshot. A JSON response may contain a partial list of elements followed by a diagnostic. Parse the complete body before accepting any records.

## Validate structure and freshness

For a workflow requesting JSON, choose the earliest acceptable data timestamp. If the query uses derived areas, check their snapshot separately. The example applies the same freshness threshold to both. For historical queries, adapt the check to the requested snapshot.

```python
import json
from datetime import datetime

def validated_elements(status, body, earliest, require_areas=False):
    if status != 200:
        raise ValueError(f"Unexpected HTTP status {status}")
    if earliest.utcoffset() is None:
        raise ValueError("Timezone required")
    result = json.loads(body)
    if not isinstance(result, dict) or "remark" in result:
        raise ValueError("Unexpected response or server diagnostic")
    elements = result.get("elements")
    if not isinstance(elements, list) or not all(
        isinstance(item, dict) for item in elements
    ):
        raise ValueError("Malformed elements")
    meta = result.get("osm3s")
    if not isinstance(meta, dict):
        raise ValueError("Missing snapshot metadata")
    fields = ["timestamp_osm_base"]
    if require_areas:
        fields.append("timestamp_areas_base")
    for field in fields:
        value = meta.get(field)
        if not isinstance(value, str):
            raise ValueError(f"Missing {field}")
        stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if stamp.utcoffset() is None or stamp < earliest:
            raise ValueError(f"Unusable {field}")
    return elements
```

Check the fields required by the downstream consumer before committing a cache entry. Keep an empty validated response distinct from a failed request. Confirm an unexpected empty result with a small control query that exercises the same filters.

## Recover and test

Limit retries to transient failures. Respect service limits and retry headers. Narrow expensive queries or partition them carefully, validating every part before merging. Check for duplicate records and incompatible snapshot times at partition boundaries.

Use local fixtures for a valid empty response, truncated JSON, an HTML body, stale metadata and a partial list followed by a remark. Ensure failed responses cannot overwrite a previously valid cache.
