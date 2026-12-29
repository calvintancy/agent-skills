#!/bin/sh
# Runs XCTest-style test files without Xcode, against the stand-in XCTest.swift beside this script.
# Usage: run-xctest-stub.sh <ModuleUnderTest> <its sources directory> <test file> [<test file> ...]
# Prints "ran N tests, F failures" and exits 1 when F > 0.
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
module=$1
sources=$2
shift 2
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/mods"
swiftc -parse-as-library -emit-module -emit-library -module-name XCTest \
    -o "$work/mods/libXCTest.dylib" -emit-module-path "$work/mods/XCTest.swiftmodule" "$here/XCTest.swift"
swiftc -emit-module -emit-library -module-name "$module" -enable-testing \
    -o "$work/mods/lib$module.dylib" -emit-module-path "$work/mods/$module.swiftmodule" "$sources"/*.swift
python3 -I - "$work/main.swift" "$@" <<'PY'
import re, sys
out = ["import XCTest", "var ran = 0"]
for path in sys.argv[2:]:
    cls = None
    for line in open(path):
        m = re.match(r"\s*(?:final )?class (\w+): XCTestCase", line)
        if m:
            cls = m.group(1); out.append(f"let i_{cls} = {cls}()"); continue
        m = re.match(r"\s*func (test\w+)\(\)( throws)?\s*\{", line)
        if m and cls:
            if m.group(2):
                out.append(f'do {{ try i_{cls}.{m.group(1)}() }} catch {{ print("{cls}.{m.group(1)} threw", error); stubFailures += 1 }}')
            else:
                out.append(f"i_{cls}.{m.group(1)}()")
            out.append("ran += 1")
out.append('print("ran \\(ran) tests, \\(stubFailures) failures")')
out.append("if stubFailures > 0 { exit(1) }")
open(sys.argv[1], "w").write("\n".join(out) + "\n")
PY
swiftc -I "$work/mods" -L "$work/mods" -lXCTest -l"$module" -Xlinker -rpath -Xlinker "$work/mods" \
    -o "$work/runtests" "$@" "$work/main.swift"
"$work/runtests"
