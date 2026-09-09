# Swift Concurrency: Performance
This is part of the Swift concurrency reference split for progressive disclosure.
See `concurrency.md` for the index.

Task creation cost, clocks, structured vs unstructured tasks, and actor
contention. Measure before applying any of it.

## Task Creation Overhead

```swift
// Bad: Excessive task creation
for item in items {
    Task {
        await process(item) // Creates N unstructured tasks
    }
}

// Good: Use a task group so the work is structured and awaited
await withTaskGroup(of: Void.self) { group in
    for item in items {
        group.addTask {
            await process(item)
        }
    }
}
```

A task group adds every task eagerly — it structures the work and waits for it,
but it does not cap parallelism. To bound it, keep a window of in-flight tasks:

```swift
await withTaskGroup(of: Void.self) { group in
    var iterator = items.makeIterator()
    let limit = 4

    for _ in 0..<limit {
        guard let item = iterator.next() else { break }
        group.addTask { await process(item) }
    }

    while await group.next() != nil {
        guard let item = iterator.next() else { continue }
        group.addTask { await process(item) }
    }
}
```

There is no `concurrentForEach` in the standard library; don't reach for one.

## Clock APIs for Efficient Timing

```swift
// Bad: Old-style sleep
Task {
    Thread.sleep(forTimeInterval: 1.0) // Blocks thread
}

// Bad: Task.sleep with nanoseconds
Task {
    try await Task.sleep(nanoseconds: 1_000_000_000)
}

// Good: Modern Clock-based approach
let clock = ContinuousClock()
try await clock.sleep(for: .seconds(1))

// Good: Measure elapsed time
let elapsed = await clock.measure {
    await expensiveOperation()
}
print("Operation took: \(elapsed)")

// Good: Custom clock for testing
struct TestClock: Clock {
    var now: Instant { .init() }
    func sleep(until deadline: Instant) async throws {
        // Instant return for tests
    }
}
```

## Structured vs Unstructured Tasks

```swift
// Bad: Unstructured tasks lose context
class Service {
    func startBackgroundWork() {
        Task {
            await longRunningWork() // No cancellation propagation
        }
    }
}

// Good: Structured tasks with proper lifecycle
class Service {
    private var workTask: Task<Void, Never>?

    func startBackgroundWork() {
        workTask = Task {
            try await withTaskCancellationHandler {
                await longRunningWork()
            } onCancel: {
                cleanup()
            }
        }
    }

    func stopWork() {
        workTask?.cancel()
    }
}

// Good: Detached tasks only for true daemons
Task.detached(priority: .background) {
    // Long-lived background monitoring
    while !Task.isCancelled {
        await checkSystemHealth()
        try await Task.sleep(for: .minutes(5))
    }
}
```

## Actor Contention Optimization

```swift
// Bad: High contention on single actor
actor Counter {
    private var value = 0

    func increment() {
        value += 1
    }
}

// Good: Reduce contention with batching
actor Counter {
    private var value = 0

    func increment(by amount: Int = 1) {
        value += amount
    }

    func batchIncrement(_ operations: [Int]) {
        value += operations.reduce(0, +)
    }
}

// Good: Or use sharding for high throughput
actor ShardedCounter {
    private var shards: [Int]

    init(shardCount: Int = ProcessInfo.processInfo.activeProcessorCount) {
        self.shards = Array(repeating: 0, count: shardCount)
    }

    func increment() {
        let shard = Int.random(in: 0..<shards.count)
        shards[shard] += 1
    }

    var total: Int {
        shards.reduce(0, +)
    }
}
```
