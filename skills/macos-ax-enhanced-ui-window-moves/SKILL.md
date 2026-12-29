---
name: macos-ax-enhanced-ui-window-moves
description: "Diagnose delayed or intermediate window frames after macOS Accessibility writes. Use when a move appears to animate, stall or fail intermittently."
---

# Check window movement during Accessibility animations

Use a disposable window in an authorized test app. Capture the original frame and confirm that the position and size attributes are settable.

1. On the application element from `AXUIElementCreateApplication`, read `AXEnhancedUserInterface` with `AXUIElementCopyAttributeValue`. Record the return code and whether the value is true, false or unavailable. This attribute is implementation dependent.
2. Issue one move. Record the return code and sample the frame immediately and at short intervals until stable or a bounded deadline. Compare the settled result with the requested frame before deciding to retry. Intermediate readings can trigger unnecessary rollback.
3. Repeat after a resize. Serialize writes per window, stop on user interaction and distinguish app-enforced limits from an animation still in progress.

Prefer waiting for the final frame. Changing enhanced accessibility can interfere with assistive technology. Only in a controlled test where explicitly authorized, compare behavior with a temporary change to the flag. Confirm it is readable and settable, save its original value, use `defer` to restore it on every return path and verify restoration. Avoid this test if another client depends on the flag.

Retest without the diagnostic change. Include unsupported attributes, an app exiting mid-operation and interruption by a manual move. Keep logs free of window titles and document content.
