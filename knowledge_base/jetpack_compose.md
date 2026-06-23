# Jetpack Compose Review Notes

## State and recomposition

- Use `remember` for local UI state that should survive recomposition.
- Use `rememberSaveable` for state that should survive configuration changes when possible.
- Avoid doing expensive work directly in composable bodies.
- Keep composables side-effect free unless using Compose side-effect APIs intentionally.

## Effects

- Use `LaunchedEffect` for suspend work tied to composition lifecycle.
- Use stable keys for effects so work does not restart unexpectedly.
- Avoid launching coroutines directly from composable bodies.

## UI structure

- Prefer small composables with clear parameters.
- Pass state and callbacks instead of passing large mutable objects.
- Add meaningful accessibility labels for icon-only buttons and custom controls.
