---
name: swiftui-progressview-macos-tint-ignored
description: "Diagnose an ignored tint on a macOS SwiftUI linear ProgressView and build an accessible determinate bar when custom rendering is needed."
---

# Diagnose a progress bar that ignores its tint

Compare a minimal linear `ProgressView` with a simple colored shape in the same window. Test active, inactive and disabled states in both appearances. Check inherited styles and modifiers. A native control may use the system accent or inactive appearance even when a view supplies a tint.

Keep native progress behavior where it meets the requirements. For determinate progress with a required custom appearance, draw the track and fill directly.

```swift
import SwiftUI

struct ProgressBar: View {
    let fraction: Double
    let color: Color
    let label: String

    var body: some View {
        if fraction.isFinite {
            let value = min(1, max(0, fraction))
            VStack(alignment: .leading) {
                Text(label)
                GeometryReader { geometry in
                    ZStack(alignment: .leading) {
                        Capsule().fill(Color.secondary.opacity(0.25))
                        Capsule().fill(color)
                            .frame(width: geometry.size.width * CGFloat(value))
                    }
                }
                .frame(height: 8)
                Text(value, format: .percent)
            }
            .accessibilityElement(children: .ignore)
            .accessibilityLabel(Text(label))
            .accessibilityValue(Text(value, format: .percent))
        } else {
            ProgressView(label)
        }
    }
}
```

Use indeterminate progress when the total is unknown or nonpositive. Keep the value readable without relying on color. Test zero, partial and complete progress, out-of-range values, narrow widths, right-to-left layout, increased contrast and VoiceOver.
