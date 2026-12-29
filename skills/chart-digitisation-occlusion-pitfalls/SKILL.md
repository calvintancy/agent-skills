---
name: chart-digitisation-occlusion-pitfalls
description: "Use when reading values from plotted marks that overlap other series, annotations, legends or clipping boundaries."
---

# Check occlusion in chart digitisation

Look for the underlying table first. If digitisation is necessary, preserve a source reference and work on an unmodified rendering. Identify each panel's plotting bounds, axis direction, baseline and scale. Calibrate with at least two known ticks and check a third tick independently.

Inspect the paint order of vector marks or the visible color regions of raster marks. A legend or label can cover the end of a bar. A white gap can be an overlay, and a clipped curve can continue outside the visible panel. Inspect neighboring marks before interpreting a gap.

- For a stacked segment, read both boundaries and take their difference in data units. Check positive and negative stacks independently.
- For an obscured endpoint, record a bound or mark it missing. Use a vector path only if its identity and clipping behavior are clear.
- Render the reconstructed points over a copy of the chart. Inspect all overlaps, extremes and a sample of ordinary points. Validate against independently reported values when possible.
- Quantify the change in the final result when uncertain points move within their plausible ranges. Avoid presenting more precision than the plot supports.
