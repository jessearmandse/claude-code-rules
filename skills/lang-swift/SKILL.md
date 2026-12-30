---
name: lang-swift
description: Modern Swift and SwiftUI development with native state management, async/await patterns, and Apple platform conventions. Use when writing or reviewing Swift code.
---

# Swift & SwiftUI Development

Write idiomatic SwiftUI code following Apple's architectural recommendations.

For toolchain changes or version-sensitive diagnostics, use the
[toolchain checklist](references/concurrency-quickstart.md). Distinguish the
compiler, SwiftPM tools version, target language mode, concurrency settings
and minimum OS before choosing a fix.

## Core Philosophy

- SwiftUI is the default UI paradigm - embrace its declarative nature
- Avoid legacy UIKit patterns and unnecessary abstractions
- Focus on simplicity, clarity, and native data flow
- Let SwiftUI handle complexity - don't fight the framework

## State Management

Use SwiftUI's built-in state tools. Note what each one *is* — the spelling
follows from that:

| Tool | Kind | Purpose |
|------|------|---------|
| `@State` | Property wrapper | Local, ephemeral view state; also owns an `@Observable` model |
| `@Binding` | Property wrapper | Two-way data flow between views |
| `@Bindable` | Property wrapper | Bindings into an `@Observable` model you don't own |
| `@Environment` | Property wrapper | Dependency injection |
| `@Observable` | Macro | Marks a reference type as observable (iOS 17+) |
| `ObservableObject` | Protocol | Legacy observable model (pre-iOS 17), held by `@StateObject` (owner) or `@ObservedObject` (passed in) |

`@Observable` replaces the whole `ObservableObject` + `@StateObject` +
`@ObservedObject` + `@Published` cluster on iOS 17+. Hold an `@Observable`
model with plain `@State` and pass it down with `.environment(_:)`.

## Quick Example

```swift
struct CounterView: View {
    @State private var count = 0

    var body: some View {
        VStack {
            Text("Count: \(count)")
            Button("Increment") {
                count += 1
            }
        }
    }
}
```

## DO:

- Write self-contained views
- Use property wrappers as intended
- Handle loading/error states explicitly
- Keep views focused on presentation
- Use Swift's type system for safety

## DON'T:

- Create ViewModels for every view
- Move state out of views unnecessarily
- Add abstraction without clear benefit
- Use Combine for simple async operations
- Fight SwiftUI's update mechanism

## Modern Swift Features

- Use Swift Concurrency (`async/await`, actors)
- Leverage Swift 6 data race safety
- Embrace value types where appropriate
- Use protocols for abstraction, not just testing

## Detailed Guides

- [Patterns](patterns.md) - State, async, and composition patterns
- [Logging](logging.md) - Swift logging conventions
- [Concurrency](references/concurrency.md) - Swift 6 strict concurrency and data race safety
- Build, test, and profiling workflow: see the `xcode-build` skill
