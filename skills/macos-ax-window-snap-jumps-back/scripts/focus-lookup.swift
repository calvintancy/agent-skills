import AppKit
import ApplicationServices

// Trace the focused elements without logging titles or identifiers.
func element(_ source: AXUIElement, _ attribute: String) -> AXUIElement? {
    var result: CFTypeRef?
    let error = AXUIElementCopyAttributeValue(source, attribute as CFString, &result)
    print("\(attribute) status=\(error.rawValue)")
    guard error == .success, let result, CFGetTypeID(result) == AXUIElementGetTypeID() else { return nil }
    return (result as! AXUIElement)
}

func run() {
    guard let app = element(AXUIElementCreateSystemWide(), kAXFocusedApplicationAttribute),
          let window = element(app, kAXFocusedWindowAttribute) else { exit(1) }
    var pid: pid_t = 0
    if AXUIElementGetPid(app, &pid) == .success {
        print("matchesFrontmostApp=\(pid == NSWorkspace.shared.frontmostApplication?.processIdentifier)")
    }
    var role: CFTypeRef?
    let error = AXUIElementCopyAttributeValue(window, kAXRoleAttribute as CFString, &role)
    let isWindow = (role as? String) == kAXWindowRole
    print("roleStatus=\(error.rawValue) windowRole=\(isWindow)")
}
NSApplication.shared.setActivationPolicy(.accessory)
DispatchQueue.main.asyncAfter(deadline: .now() + 1) { run(); exit(0) }
NSApplication.shared.run()
