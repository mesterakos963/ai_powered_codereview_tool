# Android Testing Review Notes

## Unit tests

- Put business logic in classes that can be tested without Android framework dependencies.
- Use fake dependencies for deterministic unit tests.
- Cover error cases, empty states, and boundary values.

## UI tests

- Prefer testing user-visible behavior instead of implementation details.
- Use stable semantics or test tags only when user-facing queries are not practical.
- Verify loading, success, and error states for important flows.

## Coroutine tests

- Use coroutine test utilities for suspend functions and flows.
- Avoid real delays in tests.
- Inject dispatchers when code needs to switch execution context.
