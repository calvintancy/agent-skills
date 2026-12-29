import AppKit
import ApplicationServices

let arguments = CommandLine.arguments
guard arguments.count == 4, let pid = pid_t(arguments[1]), pid > 0,
      let code = Int(arguments[2]), (0..<128).contains(code),
      let mask = Int(arguments[3]), (0...15).contains(mask) else {
    print("Usage: menu-shortcut-scan test-pid virtual-key-code ax-modifier-mask")
    exit(2)
}

func attribute(_ element: AXUIElement, _ name: String) -> CFTypeRef? {
    var value: CFTypeRef?
    let status = AXUIElementCopyAttributeValue(element, name as CFString, &value)
    return status == .success ? value : nil
}
let app = AXUIElementCreateApplication(pid)
AXUIElementSetMessagingTimeout(app, 2)
guard let bar = attribute(app, kAXMenuBarAttribute),
      CFGetTypeID(bar) == AXUIElementGetTypeID() else {
    print("Cannot read the test menu bar. Check PID, permissions and app state.")
    exit(1)
}

var matches = 0
var incomplete = 0
var limited = false
func walk(_ parent: AXUIElement, depth: Int) {
    guard depth < 12 else { limited = true; return }
    guard let children = attribute(parent, kAXChildrenAttribute) as? [AXUIElement] else { return }
    for child in children {
        let key = attribute(child, kAXMenuItemCmdVirtualKeyAttribute) as? Int
        let modifiers = attribute(child, kAXMenuItemCmdModifiersAttribute) as? Int
        if let key, let modifiers {
            if key == code && modifiers == mask { matches += 1 }
        } else if key != nil || attribute(child, kAXMenuItemCmdGlyphAttribute) != nil ||
                    attribute(child, kAXMenuItemCmdCharAttribute) != nil {
            incomplete += 1
        }
        walk(child, depth: depth + 1)
    }
}
walk(bar as! AXUIElement, depth: 0)
print("matches=\(matches) incompleteShortcutMetadata=\(incomplete) depthLimited=\(limited)")
