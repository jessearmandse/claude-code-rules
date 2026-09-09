# Swift Concurrency: Migrating to Swift 6
This is part of the Swift concurrency reference split for progressive disclosure.
See `concurrency.md` for the index.

Turning strict concurrency on in an existing codebase, in the order that keeps
the diagnostic count falling.

## Step 1: Enable Warnings in Swift 5 Mode

Turn on complete checking while staying in Swift 5 mode, so diagnostics arrive
as warnings you can work through. See *Enable Strict Concurrency* in
[concurrency-quickstart.md](concurrency-quickstart.md) for the Package.swift,
Xcode, and command-line settings.

Fix the warnings before switching the language mode to v6.

## Step 2: Fix Global Variables

```swift
// Before
var sharedFormatter = DateFormatter()

// After - Option 1: Make immutable
let sharedFormatter: DateFormatter = {
    let formatter = DateFormatter()
    formatter.dateStyle = .short
    return formatter
}()

// After - Option 2: Add actor isolation
extension DateFormatter {
    @MainActor
    static let shared: DateFormatter = {
        let formatter = DateFormatter()
        formatter.dateStyle = .short
        return formatter
    }()
}

// After - Option 3: Use nonisolated(unsafe) for legacy code
nonisolated(unsafe) var legacyGlobal: LegacyType?
```

## Step 3: Add Sendable Conformances

```swift
// Make your model types Sendable
struct User: Codable, Sendable {
    let id: UUID
    let name: String
    let email: String
}

// For reference types, ensure immutability
final class Configuration: Sendable {
    let apiKey: String
    let baseURL: URL

    init(apiKey: String, baseURL: URL) {
        self.apiKey = apiKey
        self.baseURL = baseURL
    }
}
```

## Step 4: Isolate UI Code

```swift
// Before
class ViewModel: ObservableObject {
    @Published var items: [Item] = []

    func loadItems() {
        Task {
            items = await fetchItems() // Potential race
        }
    }
}

// After
@MainActor
final class ViewModel: ObservableObject {
    @Published private(set) var items: [Item] = []

    func loadItems() async {
        items = await fetchItems() // Safe on MainActor
    }
}
```

## Step 5: Handle Callbacks and Delegates

```swift
// Before - Unclear isolation
protocol DataDelegate: AnyObject {
    func dataDidUpdate(_ data: Data)
}

// After - Explicit isolation
@MainActor
protocol DataDelegate: AnyObject {
    func dataDidUpdate(_ data: Data)
}

// Or use async alternatives
protocol DataProvider {
    func fetchData() async throws -> Data
}
```

## Progressive Migration Strategy

1. **Start with leaf modules**: Begin with modules that have few dependencies
2. **Fix simple issues first**: Immutable globals, missing Sendable conformances
3. **Isolate UI layer**: Add @MainActor to view controllers and view models
4. **Address shared state**: Convert to actors or use synchronization
5. **Enable Swift 6 mode**: Once warnings are resolved
