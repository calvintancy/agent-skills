---
name: macos-launch-agent-blocked-after-app-replace
description: "Diagnose a macOS LaunchAgent that stops starting after an app update, including OS_REASON_CODESIGNING, spawn failures and stale code requirements."
---

# Repair a login job after a bundle replacement

Identify the affected user, job label, registration mechanism and executable. Use the following steps for a user-owned plist registered with `launchctl`. For jobs managed by `SMAppService`, check its status and use the owning app's documented registration path.

## Inspect before changing anything

```sh
domain="gui/$(id -u)"
job="$domain/$label"
launchctl print "$job"
plutil -lint "$plist"
codesign --verify --deep --strict --verbose=2 "$app"
codesign -dv --verbose=4 "$app"
```

Check the configured executable path, ownership, executable bit, signature identity and login item status. A persisted code requirement can become stale when a build is replaced, especially with ad hoc signing. Look for `OS_REASON_CODESIGNING`, `spawn failed` or `needs LWCR update`. A successful request to start a job does not prove it stayed alive.

## Reload a verified job

If authorized to restart this job, preserve the current configuration and a working rollback build. Stop the loaded job before an intended replacement. Confirm the new bundle and plist are valid before reloading.

```sh
launchctl bootout "$job"
launchctl bootstrap "$domain" "$plist"
launchctl print "$job"
```

Skip `bootout` if the job is already unloaded. Investigate any other failure before continuing. A job with `RunAtLoad` may start immediately. Test an on-demand job using its usual trigger. Confirm the expected executable runs and the failure reason no longer recurs. If needed, restore the previous verified version within the approved scope.

Treat any missing app permission separately. Respect user choices in System Settings and avoid broad resets.
