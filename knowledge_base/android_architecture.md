# Android Architecture Review Notes

## State holders

- Prefer clear separation between UI state, business logic, and data access.
- Keep composables focused on rendering state and forwarding user events.
- Move non-trivial business logic into ViewModels or domain-level classes.
- Expose immutable UI state from ViewModels.

## Data flow

- Prefer unidirectional data flow: state flows down, events flow up.
- Avoid passing mutable collections directly into UI components.
- Keep side effects explicit and easy to reason about.

## Dependency boundaries

- Avoid creating repositories, network clients, or databases directly inside UI code.
- Prefer constructor injection for dependencies that are needed by services or ViewModels.
- Keep Android framework dependencies out of pure domain logic where practical.
