# React Best Practices

Write efficient, optimizable React code with React Compiler in mind.

## Core Guidelines

### Use Functional Components with Hooks

- No class components
- Manage state with `useState` or `useReducer`
- Side effects in `useEffect` or event handlers

### Keep Components Pure

```typescript
// DO: Pure render function
function UserCard({ user }: { user: User }) {
    return <div>{user.name}</div>;
}

// DON'T: Side effects in render
function UserCard({ user }: { user: User }) {
    fetch('/api/log', { method: 'POST' }); // Bad!
    return <div>{user.name}</div>;
}
```

### One-Way Data Flow

- Pass data down through props
- Lift state to common parent when sharing
- Use Context for app-wide concerns
- No global mutations

### Immutable State Updates

```typescript
// DO: Create new object
setUser({ ...user, name: 'New Name' });
setItems([...items, newItem]);

// DON'T: Mutate directly
user.name = 'New Name'; // Bad!
items.push(newItem); // Bad!
```

## useEffect Guidelines

**Think hard before using useEffect.** It's primarily for synchronization with external state.

### DON'T:

```typescript
// Bad: Setting state in useEffect
useEffect(() => {
    setDerivedValue(computeFromProps(props));
}, [props]);
```

### DO:

```typescript
// Good: Compute during render
const derivedValue = computeFromProps(props);

// Good: Event handler for user actions
const handleSubmit = () => {
    submitForm(formData);
};
```

### When useEffect is Appropriate:

- Subscribing to external data sources
- Setting up WebSocket connections
- DOM measurements
- Third-party library integration

### Always:

- Include all dependencies
- Return cleanup functions
- Don't suppress exhaustive-deps / hook lint rules (Biome
  `useExhaustiveDependencies`, Oxlint `react-hooks/exhaustive-deps`). Oxlint
  runs `unicorn`, `typescript`, and `oxc` by default and leaves React off —
  enable it with `--react-plugin` or a `plugins` entry, or these rules never
  fire

## Rules of Hooks

- Call hooks at the top level only
- Call hooks from React functions only
- No hooks in loops, conditions, or nested functions

## Refs

Use `useRef` sparingly:

**Appropriate uses:**
- Focusing inputs
- Managing animations
- Third-party library integration

**Avoid:**
- Storing reactive state
- Reading/writing during render

## React Compiler

With React Compiler enabled:

- Skip `useMemo`, `useCallback`, `React.memo`
- Write clear, simple components
- Let the compiler optimize
- Focus on correct data flow

## Composition

- Small, focused components
- Compose rather than inherit
- Extract custom hooks for reusable logic

## Concurrent rendering

React may render a component more than once before committing, and may
interrupt a render. Write renders that tolerate that:

```typescript
// DO: Functional state updates — correct under batching
setCount(c => c + 1);

// DON'T: Reads a value that may be stale
setCount(count + 1);
```

Keep render pure: no mutation of props, state, or module-level values during
render, and no side effects outside `useEffect` or an event handler.

## React 19 APIs

- `use(promise)` / `use(context)` — unwrap a promise or context during render,
  inside a Suspense boundary. Replaces most "fetch in `useEffect` then store in
  state" code.
- `useActionState` — form/action state plus pending flag, instead of hand-rolled
  `isSubmitting` state.
- `useOptimistic` — show the expected result while an action is in flight.
- `ref` is a regular prop on function components. `forwardRef` is no longer
  needed for new code.
- `<Context>` renders as a provider directly; `<Context.Provider>` is legacy.
- Document metadata (`<title>`, `<meta>`, `<link>`) can be rendered from any
  component and is hoisted to `<head>`.

## Data Fetching

- Parallel fetching when possible
- Use Suspense for loading states
- Co-locate data requirements with components
- Cache and dedupe requests

## User Experience

- Skeleton screens over spinners
- Graceful error handling with boundaries
- Render partial data as available
- Declarative loading states with Suspense
