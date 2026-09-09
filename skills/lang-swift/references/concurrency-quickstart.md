# Swift Concurrency: Quickstart and Core Concepts
This is part of the Swift concurrency reference split for progressive disclosure.
See `concurrency.md` for the index.

## Introduction

Swift 6 checks data-race safety at compile time. Code that compiles under the
Swift 6 language mode cannot race on shared mutable state, at the cost of
having to state isolation and `Sendable` conformance explicitly.

### Quick Start: Enable Strict Concurrency

**Xcode:**
```
Build Settings -> Swift Compiler - Language -> Strict Concurrency Checking -> Complete
```

**Command Line:**
```bash
swiftc -strict-concurrency=complete -swift-version 6 MyFile.swift
```

**Package.swift:**
```swift
// Swift 6 language mode: complete checking, errors.
.target(
    name: "MyTarget",
    swiftSettings: [.swiftLanguageMode(.v6)]
)

// Or stay in Swift 5 mode and get the same diagnostics as warnings.
// Don't pass both — v6 mode already implies complete checking.
.target(
    name: "MyTarget",
    swiftSettings: [.enableUpcomingFeature("StrictConcurrency")]
)
```

### What is Swift 6 Concurrency?

Swift 6's concurrency model builds upon Swift 5.5's async/await foundation with:
- **Complete data race safety** at compile time
- **Actor isolation** enforcement
- **Sendable protocol** requirements
- **Region-based isolation** for smarter type checking
- **Improved ergonomics** reducing false positives

### Key Benefits

1. **Compile-time Safety**: Catch data races before runtime
2. **Progressive Migration**: Adopt incrementally with warnings first
3. **Better Performance**: Compiler optimizations enabled by isolation guarantees
4. **Clearer Intent**: Explicit concurrency boundaries in code

## Core Concepts

### 1. Isolation Domains

Swift 6 defines clear isolation domains where data can be safely accessed:

```swift
// MainActor isolation domain - UI code
@MainActor
class ViewController: UIViewController {
    var label = UILabel() // Safe within MainActor

    func updateUI() {
        label.text = "Updated" // No await needed - same isolation
    }
}

// Custom actor isolation domain
actor DataManager {
    private var cache: [String: Data] = [:] // Protected by actor

    func store(key: String, data: Data) {
        cache[key] = data // Safe within actor
    }
}

// No isolation - must be Sendable
struct Point: Sendable {
    let x: Double
    let y: Double
}
```

### 2. Concurrency Boundaries

Data crossing concurrency boundaries must be Sendable:

```swift
// Bad: Swift 5 - Potential data race
class Model {
    var items: [Item] = []
}

func process(model: Model) async {
    await Task.detached {
        model.items.append(Item()) // Data race!
    }.value
}

// Good: Swift 6 - Compile-time error prevents data race.
// A @MainActor class is already Sendable; don't restate the conformance.
@MainActor
final class Model {
    private(set) var items: [Item] = []

    func addItem(_ item: Item) {
        items.append(item) // Safe - MainActor synchronized
    }
}
```

### 3. Region-Based Isolation

Swift 6 introduces "isolation regions" that track data flow:

```swift
// Region-based isolation allows safe transfer without Sendable.
// `tile` is non-Sendable, but the compiler proves the caller never touches it
// again after `addTask` takes it, so the transfer is safe.
func process(tiles: [Tile]) async -> [ProcessedTile] {
    await withTaskGroup(of: ProcessedTile.self) { group in
        for tile in tiles {
            group.addTask {
                await processTile(tile)      // non-Sendable value, sent once
            }
        }

        var results: [ProcessedTile] = []
        for await processed in group {
            results.append(processed)
        }
        return results
    }
}
```

The same value used *after* the transfer is what the compiler rejects:

```swift
group.addTask { await processTile(tile) }
print(tile.width)        // error: 'tile' was sent to another isolation domain
```
