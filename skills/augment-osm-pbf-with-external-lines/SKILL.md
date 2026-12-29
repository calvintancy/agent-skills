---
name: augment-osm-pbf-with-external-lines
description: "Insert external line features into a local OpenStreetMap PBF extract with pyosmium. Preserve object order, node references and the intended meaning of closed ways."
---

# Add line features to a local OSM extract

Build a derived file for a downstream reader. Keep the source extract intact and separate from the result. Confirm the terms for combining and distributing the inputs. Keep synthetic IDs local to the derived extract.

## Prepare geometry

- Verify the source coordinate reference system and transform to longitude, latitude for OSM. Do distance-based matching in appropriate units.
- Separate multipart features. For each connection, decide whether lines should share a node. A crossing on different levels may require distinct nodes even at identical coordinates. To join an existing way between its nodes, insert a shared reference into the way if the data model permits.
- Remove consecutive duplicate node references. Reject lines with fewer than two distinct nodes. Map source properties to tags the reader understands and retain a private provenance table for reconciliation.

## Write a sorted snapshot

Scan the static input with `osmium.FileProcessor` to confirm sort order and find the largest ID per object type. Allocate new IDs above each maximum in deterministic order. For a large file, use a second streaming pass with `osmium.SimpleWriter`. Write each input object with `writer.add(obj)` while it is valid.

At the first transition out of nodes, emit additional nodes in ascending order. Before the first relation, emit additional ways in ascending order. Flush pending blocks in that same order at end of input, even when a type is absent.

```python
from osmium.osm.mutable import Node, Way

def write_node(writer, key, longitude, latitude):
    writer.add_node(Node(id=key, location=(longitude, latitude)))

def write_line(writer, key, refs, tags):
    if len(set(refs)) < 2:
        raise ValueError("Degenerate line")
    writer.add_way(Way(id=key, nodes=refs, tags=tags))
```

## Read the result back

Check ordered IDs and newly introduced references. Run the downstream reader with its usual settings, including `with_areas()` when applicable. A closed way can be interpreted as an area. For a linear loop, use supported line semantics or divide it into open ways with shared endpoints if that preserves the intended behavior.

Test a loop, a crossing and a disconnected line. Compare connectivity and geometry types against expected results and inspect any change to existing features.
