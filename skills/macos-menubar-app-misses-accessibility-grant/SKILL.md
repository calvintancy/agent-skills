---
name: macos-menubar-app-misses-accessibility-grant
description: "Diagnose a macOS menu bar or LSUIElement app that continues to report missing Accessibility trust after the user changes permission."
---

# Refresh Accessibility trust in a background app

Compare `AXIsProcessTrusted()` before and after a user-initiated settings change, then after reactivating and relaunching the same build. Check that the running path and signature match the intended copy. A separate helper or terminal can have different trust.

1. Read trust in the process that performs the operation. Update the UI on the main thread on app activation, before a protected action and when the user returns to the relevant view.
2. For inactive agent apps, test whether a distributed notification helps prompt a refresh. The name below is undocumented and may change or be absent. Register once for the observer's lifetime.

```swift
DistributedNotificationCenter.default().addObserver(
    self,
    selector: #selector(refreshTrust(_:)),
    name: Notification.Name("com.apple.accessibility.api"),
    object: nil,
    suspensionBehavior: .deliverImmediately
)
```

3. In the `@objc` selector, schedule a fresh trust check on the main thread. Coalesce repeated notifications and allow a bounded delayed recheck if the system is still applying a change. Ignore the notification payload. Remove the observer when done.
4. Offer manual recheck and relaunch if needed. Ask for permission only through an explicit user action. Never edit the privacy database or treat a notification as a grant.

Verify both grant and revocation while the app is inactive. Check behavior without notification delivery and after an app update. A trusted process can still encounter unavailable Accessibility attributes or other API errors.
