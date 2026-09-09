---
name: xcode-build
description: Build, test, and run iOS/macOS/visionOS projects using the Xcode MCP server or xcodebuild. Use when working with Xcode projects, Swift packages, or Apple platform development.
---

# Xcode Build & Test

## Pick the tool first

Check what you have before choosing. If no tool named `XcodeListWindows` is available in this
session, the `xcode` MCP server is not configured — skip to `xcodebuild` and don't spend turns
looking for it.

| Situation | Tool |
|---|---|
| `XcodeListWindows` available **and** the project is open in Xcode | `xcode` MCP server |
| No `xcode` MCP server configured | `xcodebuild` |
| CI or headless | `xcodebuild` |
| Deliberate override of Xcode's scheme, configuration, or destination | `xcodebuild` |

The MCP path builds the scheme, configuration, and destination Xcode has selected, so the
product lands where the app you are testing comes from, and results come back structured.

`xcodebuild` runs get piped through `xcbeautify` for readable output
(`brew install xcbeautify`; the examples assume it is installed):

```bash
set -o pipefail && xcodebuild [flags] | xcbeautify
```

See [Xcode MCP vs. xcodebuild](xcode-mcp.md) for the tool map, the configuration trap that
silently installs stale binaries, and how to verify which product you are about to run.

## Two flags that cause most wasted time

- **`-configuration`** overrides the scheme's configuration. If the project defines custom
  configurations (`Debug-dev`, `Debug-staging`, …), passing `-configuration Debug` builds a
  *different* product into a *different* directory than the scheme would. Omit the flag and let
  the scheme decide unless you mean to override it.
- **`-sdk`** is unnecessary when you pass `-destination`, and the two can contradict each other.
  Use `-destination` alone.

## Common commands

| Task | Command |
|------|---------|
| List schemes | `xcodebuild -list -project MyApp.xcodeproj` |
| Show product paths | `xcodebuild -project MyApp.xcodeproj -showBuildSettings -scheme $SCHEME \| rg BUILT_PRODUCTS_DIR` |
| List simulators | `xcrun simctl list devices available` |
| Build | `xcodebuild -project MyApp.xcodeproj -scheme $SCHEME build` |
| Test | `xcodebuild -project MyApp.xcodeproj -scheme $SCHEME test` |
| Test plan | `xcodebuild -scheme $SCHEME -testPlan UnitTests test` |
| Clean | `xcodebuild clean -project MyApp.xcodeproj` |

Use `-project MyApp.xcodeproj` for a project and `-workspace MyApp.xcworkspace` for a workspace.
Do not point `-workspace` at `MyApp.xcodeproj/project.xcworkspace` — that is a project's
implicit workspace, not a real one, and it resolves dependencies differently.

## Resolving a simulator (canonical)

Simulator names change with every Xcode release and vary per machine, so resolve a UDID at
runtime and pass `id=`. Prefer a **booted** device so builds, installs, and any UI automation
all target the same simulator; fall back to any available one:

```bash
DEVICE_ID=$(xcrun simctl list devices -j | python3 -c '
import json, sys
runtimes = json.load(sys.stdin)["devices"].values()
devices = [d for r in runtimes for d in r if d.get("isAvailable")]
booted = [d for d in devices if d["state"] == "Booted"]
print((booted or [d for d in devices if "iPhone" in d["name"]])[0]["udid"])')
```

Every other file in this skill assumes `$DEVICE_ID` came from here. Change the name filter to
pick a different family; see [platforms.md](platforms.md) for the destination strings.

## Build for iOS Simulator

```bash
set -o pipefail && xcodebuild \
    -project $PROJECT_NAME.xcodeproj \
    -scheme $SCHEME \
    -destination "platform=iOS Simulator,id=$DEVICE_ID" \
    build | xcbeautify
```

Write the full log to a file when you need to inspect it — `| tail -N` drops the compile lines
that tell you whether your file was actually rebuilt. Tee the *raw* output: xcbeautify
reformats lines, so patterns like `Compiling MyFile` won't match its formatted output.

```bash
set -o pipefail && xcodebuild … 2>&1 | tee build.log | xcbeautify; echo "exit=$?"
rg 'Compiling MyFile|error:' build.log
```

## Install and run on a simulator

```bash
APP=$(xcodebuild -project MyApp.xcodeproj -scheme $SCHEME -showBuildSettings \
        | rg -m1 'BUILT_PRODUCTS_DIR' | sed 's/.*= //')/MyApp.app
BUNDLE_ID=$(/usr/libexec/PlistBuddy -c 'Print CFBundleIdentifier' "$APP/Info.plist")

xcrun simctl terminate $DEVICE_ID "$BUNDLE_ID" 2>/dev/null
xcrun simctl install $DEVICE_ID "$APP"
xcrun simctl launch $DEVICE_ID "$BUNDLE_ID"
```

Note the `.app` name need not match the scheme or product name — list the directory rather than
assuming (`ls -d "$BUILT_PRODUCTS_DIR"/*.app`).

## Swift packages

Scheme names differ between a package opened directly and one embedded in a workspace; confirm
with `xcodebuild -list` rather than assuming a suffix. See [Swift Package Manager](swiftpm.md).

## Platform-specific guides

- [Xcode MCP vs. xcodebuild](xcode-mcp.md) — tool selection, configuration traps, verifying products
- [Platform destinations](platforms.md) — iOS, macOS, visionOS, watchOS, tvOS
- [Swift Package Manager](swiftpm.md) — SwiftPM and workspace integration
- [Profiling](profiling.md) — Instruments and `xctrace`
