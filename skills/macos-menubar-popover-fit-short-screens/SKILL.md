---
name: macos-menubar-popover-fit-short-screens
description: "Size a macOS NSPopover for a status item on short or scaled displays. Use when content clips, the popover shifts sideways or controls fall off screen."
---

# Fit a status item popover to the active display

Resolve the display from the status item's button window just before showing the popover. Use the display's `visibleFrame` in points. If needed, convert the button's bounds through its window into screen coordinates and find the intersecting display.

For a popover shown below the button, measure available space from the lower edge of the anchor down to the bottom of the visible frame. Reserve space for the popover arrow, window chrome and margins. Measure these allowances in the target configuration.

```swift
func usableHeight(preferred: CGFloat, anchor: CGRect,
                  visible: CGRect, allowance: CGFloat) -> CGFloat {
    let top = min(anchor.minY, visible.maxY)
    let available = max(0, top - visible.minY - max(0, allowance))
    return min(max(0, preferred), available)
}
```

- Apply the same budget to `NSPopover.contentSize` and the hosted layout. Remove conflicting fixed heights. Bound the width as well.
- Keep essential controls reachable and put overflow in a scroll view. If even essential controls cannot fit, open a compact alternative or a regular resizable window.
- Recompute when opening, changing displays, adjusting text size or changing content. Avoid a resize loop by comparing proposed and actual sizes.

Verify the final window frame against the correct visible frame. Test a scaled display, a secondary display with a negative origin, different Dock positions, long text and keyboard navigation to the last control.
