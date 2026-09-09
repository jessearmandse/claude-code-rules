# Swift Concurrency: What Changed in Which Version

Part of the Swift concurrency reference split. See `concurrency.md` for the index.

Use this file to answer "can I rely on this behavior, and since when?" Proposal
numbers and versions here were checked against
[swift-evolution](https://github.com/swiftlang/swift-evolution/tree/main/proposals);
re-check there before quoting one, because status changes.

## The model you write against

| Version | Concurrency behavior you can rely on |
| --- | --- |
| 5.5-5.9 | `async`/`await`, actors, global actors, `Sendable`, structured task groups. Checking is incomplete and mostly warnings. |
| 5.10 | Full data-isolation checking available under `-strict-concurrency=complete`, still Swift 5 mode. Global-variable isolation (SE-0412), isolated default values (SE-0411). |
| 6.0 | Swift 6 language mode: data-race safety is an error. Region-based isolation, `sending`, `@isolated(any)`, `Mutex`. |
| 6.1 | `nonisolated` blocks global-actor inference (SE-0449). Additive; no migration work. |
| 6.2 | Nonisolated `async` functions run on the caller's actor (SE-0461), opt-in module-wide `@MainActor` default (SE-0466), global-actor-isolated conformances (SE-0470). |

## Proposals that change how you write code

### Swift 6.0 — the language mode

These are what the Swift 6 mode turns on or enforces. Two of them shipped
earlier and are called out inline.

- **SE-0414 Region-based isolation.** The compiler tracks which values a region
  of code owns, so a non-`Sendable` value can be *sent* into another isolation
  domain as long as the sender never touches it again. This is why most Swift 6
  code needs far fewer `Sendable` conformances than early migration guides
  assumed.
- **SE-0430 `sending` parameters and results.** Spells that transfer in an API
  signature: `func submit(_ job: sending Job)`.
- **SE-0412 Global variables** (implemented in 5.10, an error in Swift 6 mode).
  A mutable global must be `let`, isolated to a global actor, or
  `nonisolated(unsafe)`. This produces most of the diagnostics in a first
  migration.
- **SE-0431 `@isolated(any)`.** A function value carries its isolation, so
  scheduling helpers can hop to the right actor instead of taking an
  `@Sendable` closure and hoping.
- **SE-0433 `Mutex`.** Synchronous mutual exclusion in the standard library.
  Reach for it when a lock is genuinely the right tool and an actor's `await`
  would be contagious.
- **SE-0401 No isolation inference from property wrappers** (landed back in
  5.9, but you meet it during migration). `@StateObject` and friends no longer
  make the enclosing type `@MainActor` implicitly — annotate the type yourself.

### Swift 6.1

- **SE-0449 `nonisolated` cuts off global-actor inference.** Marking a type or
  extension `nonisolated` stops it inheriting `@MainActor` from context.

### Swift 6.2

- **SE-0461 `async` function isolation.** A `nonisolated async` function now
  runs on the caller's actor by default instead of hopping to the global
  executor. Two spellings control it: `nonisolated(nonsending)` (run on the
  caller's actor — the new default) and `@concurrent` (always hop off, the old
  behavior). Annotate `@concurrent` on anything that must not occupy the main
  actor.
- **SE-0466 Control default actor isolation.** A module can compile with
  `-default-isolation MainActor`, making single-threaded code the default and
  concurrency opt-in. Good fit for app targets; wrong for libraries.
- **SE-0470 Isolated conformances.** A `@MainActor` type can conform to a
  non-`Sendable` protocol with `: @MainActor Protocol`, instead of forcing
  `nonisolated` shims across the conformance.

## Checking a claim

```bash
# Status and version for a proposal
curl -s https://raw.githubusercontent.com/swiftlang/swift-evolution/main/proposals/0461-async-function-isolation.md | grep -m1 Status
```

## Resources

- [Swift 6 migration guide](https://www.swift.org/migration/documentation/migrationguide/) — start here for a real migration
- [Data-race safety](https://www.swift.org/migration/documentation/swift-6-concurrency-migration-guide/dataracesafety/)
- [The Swift Programming Language: Concurrency](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/concurrency/)
- [swift-evolution proposals](https://github.com/swiftlang/swift-evolution/tree/main/proposals) — the only authority on status
