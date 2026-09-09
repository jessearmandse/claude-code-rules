# Clippy Configuration

Detailed guide for Rust's Clippy linter.

## Running Clippy

```bash
cargo clippy
```

## Lint Groups

### Default (`clippy::all`)

Enabled by default. Contains well-tested, low false-positive lints.

### Pedantic (`clippy::pedantic`)

Opinionated lints, may have intentional false positives:

```rust
#![warn(clippy::pedantic)]
```

Expect to sprinkle `#[allow(..)]` throughout code. Clippy itself uses this group.

### Restriction (`clippy::restriction`)

Lints that restrict language features:

```rust
// Cherry-pick specific lints, don't enable entire group
#![warn(clippy::unwrap_used)]
#![warn(clippy::expect_used)]
```

> Some lints contradict each other. Never enable the whole group.

### Style (`clippy::style`)

Most opinionated warn-by-default group. Can disable and cherry-pick:

```rust
#![allow(clippy::style)]
#![warn(clippy::redundant_else)]
```

## Lint Configuration in Cargo.toml

Prefer the `[lints]` table over crate attributes or command-line flags: it is
checked in, applies to every invocation, and does not need `--` juggling.

```toml
# Cargo.toml
[lints.rust]
unsafe_code = "forbid"

[lints.clippy]
pedantic = { level = "warn", priority = -1 }   # group: lower priority
unwrap_used = "warn"                            # specific lints override it
```

Give a group a lower `priority` than the individual lints beside it. Cargo
errors out when a group and a single lint sit at the same priority with
*different* levels:

```
error: lint group `pedantic` has the same priority (0) as a lint
```

Equal levels are accepted, so a config can build fine and then break the moment
you set one lint to `allow`. Set `priority = -1` on every group and the question
never comes up.

In a workspace, declare once at the root and inherit:

```toml
# workspace Cargo.toml
[workspace.lints.clippy]
pedantic = { level = "warn", priority = -1 }

# each member Cargo.toml
[lints]
workspace = true
```

## Command Line Configuration

```bash
# Allow a lint
cargo clippy -- -Aclippy::style

# Warn on a lint
cargo clippy -- -Wclippy::box_default

# Deny (error) on a lint
cargo clippy -- -Dclippy::perf

# Combine multiple
cargo clippy -- -Aclippy::style -Wclippy::box_default -Dclippy::perf
```

## CI Configuration

Fail build on any warning:

```bash
cargo clippy -- -Dwarnings
```

> This includes rustc warnings like `dead_code`.

## Source Configuration

```rust
// Crate-level (lib.rs or main.rs)
#![allow(clippy::style)]
#![warn(clippy::pedantic)]

// Item-level
#[allow(clippy::too_many_arguments)]
fn parse(a: u8, b: u8, c: u8, d: u8, e: u8, f: u8, g: u8, h: u8) {}
```

Prefer `#[expect(...)]` (Rust 1.81+) over `#[allow(...)]` when you believe the
lint currently fires. It suppresses the lint *and* warns if the lint stops
firing, so the suppression disappears with the code that needed it:

```rust
#[expect(clippy::unwrap_used, reason = "checked by the caller")]
fn get(&self) -> &str { self.value.as_ref().unwrap() }
```

## Auto-Fix

Apply Clippy's suggestions automatically:

```bash
cargo clippy --fix

# Uncommitted changes present — pick the one that matches your tree
cargo clippy --fix --allow-dirty
cargo clippy --fix --allow-staged
```

> `--fix` refuses to run when the working tree has uncommitted changes unless
> you pass `--allow-dirty` (unstaged) or `--allow-staged`. Commit or stash
> first when you want a clean diff to review.

> Note: `--fix` implies `--no-deps` and `--all-targets`.

## Selecting Crates

Run on specific crate:

```bash
cargo clippy -p example
```

Run only on that crate (exclude dependencies):

```bash
cargo clippy --no-deps -p example
```

`--no-deps` is a `cargo clippy` flag. Passing it after `--` also works, since it
reaches `clippy-driver`, but keep it before.

## Without Cargo

For non-Cargo projects:

```bash
clippy-driver --edition 2024 -Cpanic=abort foo.rs
```

> `clippy-driver` is not a replacement for `rustc`. Artifacts may not be optimized.

## Lint Reference

Full list of lints: [Clippy Lint List](https://rust-lang.github.io/rust-clippy/master/index.html)

## Tips

- Suppress a lint you disagree with rather than contorting the code — but reach
  for `#[expect(..)]` first, and give it a `reason`
- Report false positives to the Clippy team
- Pedantic and restriction groups are opt-in for a reason
- Run `cargo check` before `cargo clippy` to catch type errors first
