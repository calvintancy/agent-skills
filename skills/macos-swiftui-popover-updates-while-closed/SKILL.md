---
name: macos-swiftui-popover-updates-while-closed
description: "Investigate hidden SwiftUI layout, subscriptions or CPU use after an NSPopover closes. Use when idle work increases after a view has been shown."
---

# Stop unnecessary work in a closed popover

Compare three equal observation intervals with the same input rate. Measure before first display, while visible and after closing. Count model deliveries, view evaluations and layout passes. Repeat open and close cycles to expose accumulating subscriptions.

1. Inspect a local profile or memory graph for retained `NSHostingController` instances, timers, observation tokens, tasks and strong captures. A hidden window may keep its view graph alive.
2. Separate state that must persist from work needed only while the popover is visible. Move persistent state outside the view and cancel display-only tasks when closing.
3. If the host remains subscribed, create a fresh hosting controller on show. In `popoverDidClose(_:)` detach `contentViewController` from that popover and clear any extra strong references to the old host. Guard against a delayed callback releasing a newly opened view. Handle detached windows separately.
4. If rebuilding is expensive, gate display updates by visibility instead. Refresh the view from current state when it reopens.

Repeat the measurements. Verify hidden layout work subsides, required background operations continue, observer counts stay stable and reopening shows current data. Check keyboard focus and state restoration after the change.
