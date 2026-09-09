---
name: lang-python
description: Python development conventions and the validation order for Python changes. Use when writing or reviewing Python code. Routes to the uv, ruff, and ty skills for tooling; adapt to pip/poetry and mypy/pyright when a project uses those.
---

# Python Development

Write type-safe Python code with modern tooling.

## Core Principles

- Prefer `uv` for package management
- Prefer `httpx` over `requests` for HTTP
- Use types everywhere possible

## Tooling

Three companion skills own the tool detail. Load the one you need instead of
guessing flags:

| Skill | Covers |
| --- | --- |
| `uv` | Package and project management (replaces pip, pipx, poetry, pyenv) |
| `ruff` | Linting and formatting (replaces flake8, black, isort) |
| `ty` | Type checking (replaces mypy, pyright) |

Those skills also decide how to invoke each tool — `uv run <tool>` when it is a
project dependency, `uvx <tool>` for a one-off. Don't hardcode one form here.

## Validation Workflow

After implementing Python code, in this order:

1. Lint and format with `ruff` (check first, then format).
2. Type check with `ty`.

Scope fixes to the code you changed. Reformatting a file the project never
formatted buries your actual diff.

## When the project uses a different toolchain

Follow what the repository already has; don't add a second linter, formatter, or
type checker beside a configured one. Map the same three steps onto it:

| Step | Alternatives |
| --- | --- |
| Packaging | `python -m pip`, Poetry, PDM |
| Lint and format | Black + Flake8 + isort |
| Type check | mypy, Pyright |

Config files tell you which: `[tool.ruff]` / `ruff.toml`, `[tool.ty]` /
`ty.toml`, `[tool.mypy]` / `mypy.ini`, `pyrightconfig.json`.
