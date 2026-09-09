# Biome

Integrated linter, formatter, and assist actions for JavaScript and TypeScript.

Use this reference when the project already has `biome.json` / `biome.jsonc`, or when adding Biome as a single-tool toolchain.

Docs: https://biomejs.dev/

## Commands

Prefer project scripts (`check`, `lint`, `format`). Otherwise invoke the local binary through the project's package manager:

```bash
# Check lint + format
pnpm exec biome check ./src
bunx biome check ./src
npx @biomejs/biome check ./src

# Fix safe issues
pnpm exec biome check --write ./src

# Fix including unsafe fixes (review the diff)
pnpm exec biome check --write --unsafe ./src

# Lint only
pnpm exec biome lint ./src

# Format only
pnpm exec biome format --write ./src
```

## Configuration

Create `biome.json` in the project root:

```json
{
    "$schema": "https://biomejs.dev/schemas/2.5.12/schema.json",
    "linter": {
        "enabled": true,
        "rules": {
            "recommended": true,
            "suspicious": {
                "noExplicitAny": "error"
            }
        }
    },
    "formatter": {
        "enabled": true,
        "indentStyle": "space",
        "indentWidth": 4
    },
    "assist": {
        "enabled": true,
        "actions": {
            "source": {
                "organizeImports": "on"
            }
        }
    },
    "javascript": {
        "formatter": {
            "quoteStyle": "single",
            "semicolons": "always"
        }
    }
}
```

Pin `$schema` to the installed version, not a remembered one — `biome init`
writes the exact version it ships with, so generate the file rather than typing
the URL.

Biome 2.x `init` writes `"rules": { "preset": "recommended" }`; the older
`"recommended": true` spelling above still validates.

## Rule Groups

All eight groups, as the schema defines them:

- **correctness**: guaranteed bugs (recommended, on by default)
- **suspicious**: likely bugs or useless code
- **style**: consistent style
- **complexity**: overly complex code
- **performance**: code with avoidable runtime cost
- **security**: potential security flaws
- **a11y**: accessibility rules for React/HTML
- **nursery**: new rules, not covered by the recommended preset

Most recommended rules default to `warn`, including correctness ones — check a
specific rule with `biome explain <ruleName>` rather than assuming a severity.

## Assist Actions

Assist actions always offer a code fix. `biome init` turns on
`organizeImports` only; the rest are opt-in. The `source` group:

- **organizeImports**: sort and group imports
- **useSortedKeys**: sort object keys
- **useSortedPackageJson**: canonical `package.json` key order
- **useSortedAttributes** / **useSortedProperties**: JSX attributes, CSS properties
- **useSortedInterfaceMembers** / **useSortedTypeFields** / **useSortedEnumMembers**: TypeScript declarations
- **useSortedSelectionSet**: GraphQL selection sets
- **noDuplicateClasses**: duplicate CSS classes

Confirm the current set against the schema: `biome explain <actionName>`.

```bash
# Assist only
pnpm exec biome check --formatter-enabled=false --linter-enabled=false

# All checks including assist
pnpm exec biome check --write ./src
```

## Suppressions

```typescript
// biome-ignore lint/suspicious/noExplicitAny: external API requires any
const data: any = externalApi.getData();

// biome-ignore format: matrix alignment
const matrix = [
    [1, 0, 0],
    [0, 1, 0],
];
```

## Editor

```json
{
    "editor.defaultFormatter": "biomejs.biome",
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.fixAll.biome": "explicit",
        "source.organizeImports.biome": "explicit",
        "source.action.useSortedKeys.biome": "explicit"
    }
}
```

- `source.fixAll.biome` — safe lint fixes
- `source.organizeImports.biome` — sort imports
- `source.action.useSortedKeys.biome` — sort object keys

## Migrate from ESLint

```bash
pnpm exec biome migrate eslint
```

Then deal with the backlog one of two ways — `--suppress` and `--write` are
mutually exclusive, and `--suppress` takes no value of its own:

```bash
# Fix what can be fixed
pnpm exec biome lint --write --unsafe

# Or park the rest behind suppression comments with a reason
pnpm exec biome lint --suppress --reason="suppressed due to migration"
```

The second writes `// biome-ignore lint/<group>/<rule>: <reason>` above each
violation, so the reason shows up in the diff.
