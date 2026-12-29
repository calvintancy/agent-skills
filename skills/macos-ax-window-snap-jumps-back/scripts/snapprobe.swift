import AppKit
import ApplicationServices

func attr(_ element: AXUIElement, _ name: String) -> CFTypeRef? {
    var value: CFTypeRef?
    let status = AXUIElementCopyAttributeValue(element, name as CFString, &value)
    return status == .success ? value : nil
}

func testWindow(_ pid: pid_t, _ marker: String) -> AXUIElement {
    let app = AXUIElementCreateApplication(pid)
    let windows = attr(app, kAXWindowsAttribute) as? [AXUIElement] ?? []
    let matches = windows.filter { (attr($0, kAXTitleAttribute) as? String)?.contains(marker) == true }
    guard matches.count == 1, let window = matches.first else {
        print("Expected exactly one test window. Check the PID, marker and Accessibility access.")
        exit(1)
    }
    return window
}

func frame(_ window: AXUIElement) -> String {
    var point = CGPoint.zero
    var size = CGSize.zero
    guard let p = attr(window, kAXPositionAttribute), CFGetTypeID(p) == AXValueGetTypeID(),
          let s = attr(window, kAXSizeAttribute), CFGetTypeID(s) == AXValueGetTypeID(),
          AXValueGetValue(p as! AXValue, .cgPoint, &point),
          AXValueGetValue(s as! AXValue, .cgSize, &size) else {
        print("Frame unavailable.")
        exit(1)
    }
    return String(format: "(%.1f, %.1f, %.1f x %.1f)", point.x, point.y, size.width, size.height)
}

func write(_ window: AXUIElement, _ rect: CGRect, order: String) {
    var point = rect.origin
    var size = rect.size
    for step in order {
        let key = step == "p" ? kAXPositionAttribute : kAXSizeAttribute
        let value = step == "p" ? AXValueCreate(.cgPoint, &point) : AXValueCreate(.cgSize, &size)
        guard let value else { exit(1) }
        let status = AXUIElementSetAttributeValue(window, key as CFString, value)
        print("\(key) status=\(status.rawValue)")
        guard status == .success else { exit(1) }
    }
}

func rectangle(_ parts: ArraySlice<String>) -> CGRect {
    let values = parts.compactMap { Double($0) }
    guard values.count == 4, values.allSatisfy({ $0.isFinite }), values[2] > 0, values[3] > 0 else {
        print("Supply numeric coordinates and positive dimensions.")
        exit(2)
    }
    return CGRect(x: values[0], y: values[1], width: values[2], height: values[3])
}

let args = CommandLine.arguments
guard (args.count == 4 && ["frame", "watch"].contains(args[3])) ||
      (args.count == 8 && ["direct", "set"].contains(args[3])),
      let pid = pid_t(args[1]), pid > 0,
      !args[2].trimmingCharacters(in: .whitespacesAndNewlines).isEmpty else {
    print("Usage: snapprobe test-pid marker frame|watch OR test-pid marker set|direct x y width height")
    exit(2)
}
let window = testWindow(pid, args[2])
print("initial", frame(window))
if args.count == 8 {
    write(window, rectangle(args[4...]), order: "psp")
    print("immediate", frame(window))
}
if args[3] == "watch" || args[3] == "direct" {
    let start = Date()
    for step in 1...20 {
        RunLoop.current.run(until: start.addingTimeInterval(Double(step) / 10))
        print("+\(step * 100)ms", frame(window))
    }
}
