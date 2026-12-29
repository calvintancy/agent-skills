---
name: macos-global-hotkey-conflict-audit
description: "Investigate macOS global shortcut conflicts using system settings, temporary Carbon registration and Accessibility menu inspection."
---

# Audit a global keyboard shortcut

Record the proposed physical virtual key code, modifiers and active keyboard layout. Check system shortcuts and the app's own assignments first. Allow the user to remap or disable the binding.

## Check registration

Run from the skill directory in a controlled session with the app's own binding released. Supply a decimal virtual key code and a comma-separated list of `cmd`, `ctrl`, `opt` or `shift`.

```sh
swift scripts/hotkey-probe.swift "$keycode" "$modifiers"
```

The probe briefly attempts exclusive Carbon registration, then immediately unregisters. `eventHotKeyExistsErr` indicates a registration conflict. Record other failures separately. Success only describes that moment. System actions, menu commands and event handlers can still overlap.

## Check menus

With permission to inspect the test app through Accessibility, supply its PID, the same decimal virtual key code and an Accessibility modifier mask.

```sh
swift scripts/menu-shortcut-scan.swift "$pid" "$keycode" "$mask"
```

For `AXMenuItemCmdModifiers` start at zero for Command. Add 1 for Shift, 2 for Option, 4 for Control and 8 if Command is absent. These values differ from Carbon flags. The probe counts matches and reports incomplete metadata without collecting menu titles. Dynamic menus and shortcuts exposed only as glyphs or characters need a manual check.

Verify the app receives one action per press, ordinary menu shortcuts still work and disabling the binding releases it. Repeat with the supported layouts and after relaunch.
