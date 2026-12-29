---
name: macos-ax-window-snap-jumps-back
description: "Diagnose macOS Accessibility window changes that reverse, miss their target or report success before the frame settles. Includes focused-window and write-order probes."
---

# Trace a window frame change

Use a disposable, resizable window with a unique test marker in its title. Obtain its PID and record its original geometry. Only run the probes with permission to use Accessibility and move the test window. Run commands from this skill's directory.

## Separate focus from geometry

- Run `swift scripts/focus-lookup.swift` while the test window has focus. Check the system-wide focused application, its focused window and the window role. Focus may change while a shortcut or menu is active.
- Run `swift scripts/snapprobe.swift "$pid" "$marker" frame`. Check that the window is movable, resizable and outside full-screen mode. Compare positions in the same coordinate system. Account for display origins and visible bounds.
- Use `watch` in place of `frame` to sample while triggering the action manually. Distinguish a missed invocation from a later frame change.

## Test one write sequence at a time

```sh
swift scripts/snapprobe.swift "$pid" "$marker" direct "$x" "$y" "$width" "$height"
swift scripts/ordertest.swift "$pid" "$marker" psp \
  "$sx" "$sy" "$sw" "$sh" "$x" "$y" "$width" "$height"
```

The order test starts from the supplied initial rectangle. Compare `psp` (position, size, position) with `sps` (size, position, size) from the same settled start. Record each Accessibility error. A successful write can still be constrained by minimum size, display bounds or the app's own layout. Check delayed results with `watch`.

If direct writes settle correctly, inspect the caller for duplicate actions, premature rollback, stale focus and conflicting observers. Retry only a bounded number of times and never override a later user move. Restore the original rectangle with `set` in place of `direct` and verify it with `frame`.
