---
name: leaflet-react-strictmode-vanishing-layers
description: "Diagnose missing Leaflet layers after React development remounts. Check map ownership, effect cleanup, stale references and late asynchronous updates."
---

# Recover missing Leaflet layers in React

When the base layer appears but vectors disappear in development, check which map owns each layer. React Strict Mode can run effect setup, cleanup and setup again. A ref can still point to a layer attached to the first map after that map has been removed.

## Trace one mount cycle

Log a temporary identifier for each map created and destroyed. At the point where data arrives, check the current map, its container, `map.hasLayer(group)` and `group.getLayers().length`. A populated group can be detached. A visible group can also be hidden by a higher pane, missing CSS, zero container height or an outdated viewport.

## Tie each resource to its owner

For a component with a stable container, create a group for each map instance. Update its contents in a second effect. Keep the dependencies aligned if the component later supports changing map configuration.

```js
function useVectors(container, data) {
  const owner = React.useRef(null)

  React.useEffect(() => {
    const map = L.map(container.current)
    const group = L.geoJSON().addTo(map)
    const current = {map, group}
    owner.current = current

    return () => {
      if (owner.current === current) owner.current = null
      map.remove()
    }
  }, [container])

  React.useEffect(() => {
    const current = owner.current
    if (!current) return
    const {map, group} = current
    group.clearLayers()
    if (data) group.addData(data)
    const bounds = group.getBounds()
    if (bounds.isValid()) map.fitBounds(bounds)
  }, [container, data])
}
```

This example fits the view on each update. If users control the camera, fit once per map or only on explicit request. Set an initial view separately when empty data is valid. Abort outstanding fetches and unregister external listeners during cleanup. Reject late responses if the owner or request has changed.

Keep Strict Mode enabled while testing. Exercise initial data, delayed data, replacement with an empty collection, unmount and remount. Check a production build too. Verify actual paint and interaction in addition to object counts.
