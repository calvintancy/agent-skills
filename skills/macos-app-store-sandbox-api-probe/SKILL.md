---
name: macos-app-store-sandbox-api-probe
description: "Test whether a macOS API works under App Sandbox by comparing disposable signed builds, including failures that occur before startup."
---

# Compare macOS API access with App Sandbox enabled

Build a minimal local fixture that exercises only the API being evaluated. Use a unique test bundle identifier, an isolated directory and non-sensitive inputs. Avoid changing any installed app or privacy settings.

## Select a probe

Each Swift file in `scripts/` is an independent executable. The probes report availability or error codes. They omit identifiers and returned data.

| File | What it checks |
| --- | --- |
| `sbprobe.swift` | Startup, sandbox environment hint and the process's Accessibility trust state |
| `process-access.swift` | `proc_pidinfo` and `proc_pid_rusage` for the current process or one authorized test PID |
| `network-access.swift` | Whether System Configuration exposes interface and store information |
| `helpers.swift` | Whether `sysctl` can query the current process or a specified test helper PID |

## Run a controlled comparison

1. Choose one file and compile it with `swiftc`. Put the executable in a disposable `.app/Contents/MacOS/` directory. Supply a `Contents/Info.plist` with a unique `CFBundleIdentifier`, matching `CFBundleExecutable` and `CFBundlePackageType` set to `APPL`. Validate with `plutil -lint`. A bare executable can fail during sandbox initialization before application code runs.
2. First sign the test bundle without the sandbox entitlement. Run the executable directly inside the bundle to capture its output. Record the launch context, OS version, exit status and each API result.
3. Sign the same disposable bundle again with the supplied minimal entitlement. Run the same command with the same arguments and launch context. Start from this skill's directory with `app` set to the test bundle and `executable` to its binary name.

```sh
codesign --force --sign - "$app"
"$app/Contents/MacOS/$executable"
codesign --force --sign - --entitlements scripts/ent.plist "$app"
codesign --verify --strict "$app"
codesign -d --entitlements - "$app"
"$app/Contents/MacOS/$executable"
```

Stop if signing or verification fails. For a helper comparison, append the same test PID to both invocations and ensure it stays alive.

## Interpret results

Compare startup, return codes, short reads and missing data separately. A sandbox environment variable is only a hint. Check signed entitlements and account for privacy grants, process identity and launch context. A successful ad hoc test cannot establish App Store eligibility. Repeat necessary checks with the intended distribution configuration. Clean up only test artifacts you own. Report any system-created test container separately.
