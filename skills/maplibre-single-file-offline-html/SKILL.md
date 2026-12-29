---
name: maplibre-single-file-offline-html
description: "Build a self-contained MapLibre GL JS page that opens offline. Package styles, workers, glyphs and data, then verify rendering with an empty cache."
---

# Package MapLibre in an offline HTML file

## Inventory dependencies

List every resource required from startup through interaction. Include the renderer, CSS, worker code, style imports, sources, tiles, sprites, fonts, glyph ranges and optional controls. Confirm permission to redistribute each resource and retain required attribution. Omit unused features and assets. A single file exposes its entire contents to anyone who receives it.

Choose a browser build that can initialize workers under the intended content security policy and `file://` origin. Inspect the built script for module imports, dynamic chunks and external worker URLs. A bundled main script can still launch a worker that requests a separate file. Test the actual target browser early.

## Resolve assets locally

Pass the style as an object. Inline small GeoJSON sources directly. For binary assets, create a build-time index keyed by the exact URLs the style will request. Register a protocol before constructing the map.

```js
function useEmbeddedAssets(assets) {
  maplibregl.addProtocol("embedded", async ({url}) => {
    if (!Object.prototype.hasOwnProperty.call(assets, url)) {
      throw new Error("Missing embedded resource: " + url)
    }
    const bytes = Uint8Array.from(atob(assets[url]),
      char => char.charCodeAt(0))
    return {data: bytes.buffer}
  })
}
```

This decoder expects base64 of the original bytes. For gzip payloads, decompress with `DecompressionStream` or a bundled decoder before returning the buffer. Verify byte equality after round trips. Match encoded font names, glyph ranges and sprite variants. Escape inline JSON for HTML script contexts, including literal less-than signs. Load optional large sources with `setData` on demand to limit initial memory use.

## Test the file in isolation

Open a fresh copy in a clean browser profile with the network disconnected. Capture resource requests, worker errors and map error events. Toggle every layer and exercise labels, icons and zoom levels. Deliberately omit an asset in a test build to confirm a visible diagnostic.

Resize the map after layout changes. Check `getPadding()` and available canvas dimensions before calling `fitBounds`. Test narrow windows and repeat initialization without cached resources.
