# Swift Concurrency: Best Practices
This is part of the Swift concurrency reference split for progressive disclosure.
See `concurrency.md` for the index.

Design guidance for new concurrent code. For the compiler rules behind these,
see `concurrency-safety-sendable.md` and `concurrency-actors.md`.

## 1. Design for Sendability

```swift
// Bad: Avoid mutable reference types
class Settings {
    var theme: Theme
    var notifications: Bool
}

// Good: Prefer value types or immutable reference types
struct Settings: Sendable {
    let theme: Theme
    let notifications: Bool
}

// Good: Or use actors for mutable state
actor SettingsManager {
    private var settings: Settings

    func update(theme: Theme) {
        settings = Settings(
            theme: theme,
            notifications: settings.notifications
        )
    }
}
```

## 2. Minimize Actor Hops

```swift
// Bad: Excessive actor hopping
@MainActor
class ViewModel {
    func processData() async {
        let data = await dataActor.getData()
        let processed = await processorActor.process(data)
        let formatted = await formatterActor.format(processed)
        updateUI(formatted)
    }
}

// Good: Batch operations
@MainActor
class ViewModel {
    func processData() async {
        let result = await dataActor.getProcessedAndFormattedData()
        updateUI(result)
    }
}
```

## 3. Use nonisolated for Pure Functions

```swift
actor Calculator {
    private var history: [Calculation] = []

    // Good: Pure functions don't need isolation
    nonisolated func add(_ a: Double, _ b: Double) -> Double {
        a + b
    }

    nonisolated func multiply(_ a: Double, _ b: Double) -> Double {
        a * b
    }

    // State-modifying functions need isolation
    func recordCalculation(_ calc: Calculation) {
        history.append(calc)
    }
}
```

## 4. Leverage Structured Concurrency

```swift
// Good: Use task groups for parallel work
func downloadImages(urls: [URL]) async throws -> [UIImage] {
    try await withThrowingTaskGroup(of: (Int, UIImage).self) { group in
        for (index, url) in urls.enumerated() {
            group.addTask {
                let image = try await downloadImage(from: url)
                return (index, image)
            }
        }

        var images = Array<UIImage?>(repeating: nil, count: urls.count)
        for try await (index, image) in group {
            images[index] = image
        }

        return images.compactMap { $0 }
    }
}
```

## 5. Handle Cancellation Properly

```swift
func longRunningOperation() async throws -> Result {
    try await withTaskCancellationHandler {
        var progress = 0.0

        while progress < 1.0 {
            try Task.checkCancellation()

            // Do work...
            progress += 0.1

            try await Task.sleep(for: .seconds(1))
        }

        return result
    } onCancel: {
        // Cleanup resources
        cleanupOperation()
    }
}
```
