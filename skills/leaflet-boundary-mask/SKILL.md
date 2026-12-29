---
name: leaflet-boundary-mask
description: "Dim areas outside a polygon in Leaflet. Handle interior holes, disconnected shapes, map bounds and interactions across view changes."
---

# Mask the area outside a boundary in Leaflet

Decide which controls the map needs. An inverse mask changes the appearance. Bounds constrain the camera. An explicit geometry check determines whether to accept an interaction. Apply each independently.

## Build an inverse mask

Start with a validated GeoJSON Polygon or MultiPolygon in longitude, latitude order. Dissolve overlapping polygons first. With the even-odd fill rule, overlaps would otherwise invert twice. Split geometries that cross the antimeridian before using ordinary rectangular bounds. Use a single world copy for the following example.

```js
function installMask(map, geometry) {
  const pane = map.getPane("mask") || map.createPane("mask")
  pane.style.zIndex = "350"
  pane.style.pointerEvents = "none"

  const bounds = L.geoJSON(geometry).getBounds()
  const parts = geometry.type === "Polygon"
    ? [geometry.coordinates] : geometry.coordinates
  const rings = parts.flatMap(part =>
    part.map(ring => ring.map(([lng, lat]) => L.latLng(lat, lng))))
  const mask = L.polygon([], {
    pane: "mask", interactive: false, stroke: false,
    fillRule: "evenodd", fillColor: "#222", fillOpacity: 0.55
  }).addTo(map)

  function redraw() {
    const b = map.getBounds().extend(bounds).pad(0.5)
    const frame = [b.getNorthWest(), b.getNorthEast(),
                   b.getSouthEast(), b.getSouthWest()]
    mask.setLatLngs([frame, ...rings])
  }

  redraw()
  map.on("moveend resize", redraw)
  return () => {
    map.off("moveend resize", redraw)
    mask.remove()
  }
}
```

Place the mask above the base layer and below the overlays that should stay visible. Check custom panes and canvas renderers for unexpected stacking. To keep the viewport near the shape, use `fitBounds`, `setMaxBounds` and an appropriate minimum zoom. Revisit the zoom limit after resizing.

## Verify behavior

Try a polygon with an interior hole and a separate polygon. Expect both interiors to remain clear and the hole to be shaded. Test after resizing, panning and zooming. For restricted clicks, evaluate the original geometry with a point-in-polygon test and choose a boundary policy. If outside data is sensitive, filter it before distribution. Users can remove a client-side mask.
