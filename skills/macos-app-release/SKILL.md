---
name: macos-app-release
description: "Prepare, validate, publish or install a macOS app release. Use when checking version metadata, build provenance, signing or package integrity."
---

# Release a macOS app

## Identify the release

1. Confirm the app, source revision, target systems and distribution channel. Read the existing build and release instructions. Check what the owner has authorized for publication, installation and changes to the machine.
2. Find where the build gets `CFBundleShortVersionString` and `CFBundleVersion`. Update the source of those values according to the channel's version rules. Review the diff for unintended changes, including plist reformatting.
3. Run the release build and test suite from the intended revision. Check the exit status, skipped tests and any required CI checks. Record which checks were unavailable.

## Verify the package

Use the resulting bundle as `app` and the final archive, disk image or installer as `artifact`. Run each applicable check and investigate failures before publishing.

```sh
plist="$app/Contents/Info.plist"
plutil -lint "$plist"
plutil -extract CFBundleShortVersionString raw -o - "$plist"
plutil -extract CFBundleVersion raw -o - "$plist"
executable=$(plutil -extract CFBundleExecutable raw -o - "$plist")
lipo -archs "$app/Contents/MacOS/$executable"
codesign --verify --deep --strict --verbose=2 "$app"
codesign -dv --verbose=4 "$app"
shasum -a 256 "$artifact"
```

Compare the bundle identifier, signature identity, entitlements, versions and architectures to the intended channel. Check notarization and stapling where required. A valid local signature alone cannot establish distribution eligibility. Test the packaged build in an isolated location, including clean launch and upgrade behavior.

## Deliver and verify

- For authorized publication, release the verified artifact from the tested revision. Confirm the version and digest after download. Keep a record of the revision, artifact digest and release URL.
- For authorized replacement, quit the old app and retain a rollback copy. Verify the path and version of the running build after installation. Check only the features the app uses. Let the user handle any OS permission prompts.
- Report preparation, publication and installation separately, along with any unresolved checks.
