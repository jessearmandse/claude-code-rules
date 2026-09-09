# Testing with Vitest

Patterns and conventions for Vitest testing.

## Framework

All tests use Vitest: `describe`, `it`, `expect`, `vi`

## File Organization

- Logic tests: `*.test.ts`
- Component tests: `*.test.tsx`
- Co-locate tests with source files
- Configuration in `vitest.config.ts`

## Setup/Teardown

```typescript
beforeEach(() => {
    vi.resetAllMocks();
});

afterEach(() => {
    vi.restoreAllMocks();
});
```

## Mocking

### ES Modules

Type `importOriginal` with the module you are mocking. Untyped, it returns
`unknown` and spreading it fails to compile:

```typescript
import { vi } from 'vitest';

vi.mock('node:os', async (importOriginal) => {
    const actual = await importOriginal<typeof import('node:os')>();
    return {
        ...actual,
        homedir: vi.fn(() => '/home/test'),
    };
});
```

Partial-mock the same thing with `importActual` when you prefer a plain factory:

```typescript
vi.mock('./config', async () => {
    const actual = await vi.importActual<typeof import('./config')>('./config');
    return { ...actual, loadConfig: vi.fn() };
});
```

### Hoisting

Vitest hoists `vi.mock` calls above the imports in the same file, so where you
type them does not change when they run. What matters is that the factory
cannot reference a variable declared in normal module scope — that variable is
still uninitialized when the factory runs:

```typescript
// Broken: `myMock` is not initialized yet when the factory runs
const myMock = vi.fn();
vi.mock('./module', () => ({ myFunction: myMock }));

// Correct: vi.hoisted lifts the declaration alongside the mock
const myMock = vi.hoisted(() => vi.fn());
vi.mock('./module', () => ({ myFunction: myMock }));
```

Reach for `vi.doMock` when you need a mock applied at a specific point instead
of hoisted — it is not hoisted, and it only affects imports evaluated after it.

### Mock Functions

```typescript
const mock = vi.fn();

// Define behavior
mock.mockImplementation(() => 'result');
mock.mockResolvedValue('async result');
mock.mockRejectedValue(new Error('fail'));
```

### Spying

```typescript
const spy = vi.spyOn(object, 'methodName');

afterEach(() => {
    spy.mockRestore();
});
```

## Commonly Mocked Modules

- **Node.js built-ins**: `fs`, `fs/promises`, `os`, `path`, `child_process`
- **Third-party SDKs**: HTTP clients (`axios`, `node-fetch`) and external service SDKs
- **Internal modules**: sibling packages in a monorepo

## React Component Testing

Component tests need a DOM environment (`jsdom` or `happy-dom`) in `vitest.config.ts`.

```typescript
import { render, screen } from '@testing-library/react';
import { MyComponent } from './MyComponent';

it('renders the expected content', () => {
    render(<MyComponent />);
    expect(screen.getByText('Expected text')).toBeInTheDocument();
});
```

`toBeInTheDocument()` comes from `@testing-library/jest-dom` — register it in the Vitest
setup file with `import '@testing-library/jest-dom/vitest'`. For Ink CLI components there is
no DOM; use `ink-testing-library` and assert on `lastFrame()` output instead.

## Async Testing

```typescript
it('handles async operations', async () => {
    await expect(promise).resolves.toBe('value');
    await expect(badPromise).rejects.toThrow('error');
});
```

### Fake Timers

```typescript
vi.useFakeTimers();

await vi.advanceTimersByTimeAsync(1000);
await vi.runAllTimersAsync();
```

## Best Practices

- Examine existing tests before adding new ones
- Pay attention to mocks at top of test files
- Test public APIs, not internals
- If you need to spy on unexported functions, consider extracting them to a separate module
