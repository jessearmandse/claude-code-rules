# Platform Destinations

Configure `-destination` for different Apple platforms. The flag traps (`-sdk` vs
`-destination`, `-configuration`) and the canonical `$DEVICE_ID` resolution live in
[SKILL.md](SKILL.md); this file is only the destination strings.

Names are fine for a throwaway command you are about to run and read yourself; use `id=` in
anything scripted or reused.

```bash
xcrun simctl list devices available          # all installed simulators
xcrun simctl list devices booted             # currently booted
```

## iOS Simulator

```bash
-destination "platform=iOS Simulator,id=$DEVICE_ID"
# or, by name, when you have just confirmed it exists:
-destination "platform=iOS Simulator,name=iPhone 17 Pro"
```

## iOS device

```bash
-destination "platform=iOS,id=<device-udid>"
-destination "generic/platform=iOS"          # build without a specific device attached
```

## macOS

```bash
-destination "platform=macOS"
-destination "platform=macOS,arch=arm64"     # pin the architecture
```

## visionOS / watchOS / tvOS Simulator

```bash
-destination "platform=visionOS Simulator,id=$DEVICE_ID"
-destination "platform=watchOS Simulator,id=$DEVICE_ID"
-destination "platform=tvOS Simulator,id=$DEVICE_ID"
```

These simulators are optional Xcode components and are frequently not installed. Confirm with
`xcrun simctl list devices available` before assuming a destination exists — a missing runtime
fails with an unhelpful "Unable to find a device matching the provided destination specifier".

## Complete examples

### iOS test on a resolved simulator

```bash
set -o pipefail && xcodebuild \
    -project MyApp.xcodeproj \
    -scheme $SCHEME \
    -destination "platform=iOS Simulator,id=$DEVICE_ID" \
    test | xcbeautify
```

### macOS test

```bash
set -o pipefail && xcodebuild \
    -scheme $SCHEME \
    -destination "platform=macOS" \
    test | xcbeautify
```

### Multiple destinations in one invocation

```bash
set -o pipefail && xcodebuild \
    -scheme $SCHEME \
    -destination "platform=iOS Simulator,id=$IPHONE_ID" \
    -destination "platform=iOS Simulator,id=$IPAD_ID" \
    test | xcbeautify
```
