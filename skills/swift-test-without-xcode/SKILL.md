---
name: swift-test-without-xcode
description: "Run Swift package checks with macOS Command Line Tools when SwiftPM cannot import Testing or XCTest. Includes a limited synchronous XCTest stand-in."
---

# Check Swift code without a full Xcode installation

Run `xcode-select -p`, `swift --version` and `swift test`. Identify the exact missing import. Inspect the selected toolchain before adding paths. Keep changes local to the command.

## Swift Testing

If the selected Command Line Tools include `Testing.framework` but SwiftPM cannot locate it, run from the package root.

```sh
root="$(xcode-select -p)/Library/Developer"
F="$root/Frameworks"
L="$root/usr/lib"
test -d "$F/Testing.framework" &&
swift test -Xswiftc -F -Xswiftc "$F" -Xlinker -F -Xlinker "$F" \
  -Xlinker -rpath -Xlinker "$F" -Xlinker -rpath -Xlinker "$L"
```

For availability errors, check the declared deployment target against the APIs under test. Avoid raising a package's minimum supported OS solely for this check.

## XCTest

Use a compatible Xcode toolchain or an existing CI test job for full XCTest coverage. For a local smoke check of a standalone module, the bundled runner compiles a small substitute for commonly used assertions.

```sh
sh scripts/run-xctest-stub.sh "$module" "$sources" "$test_file"
```

Run from the skill directory with a module name, a flat directory of Swift source files and one or more test file paths. Review the inputs before executing them. The runner uses `swiftc` and Python 3. It discovers simple `class …: XCTestCase` declarations and synchronous `func testName()` methods, including `throws`, with the opening brace on the same line.

Check expected and discovered test counts. Use a separate intentionally failing fixture to confirm failures propagate. The substitute omits XCTest lifecycle behavior, asynchronous tests, package dependency resolution and full test discovery. Label its results as partial and report any unrun tests.
