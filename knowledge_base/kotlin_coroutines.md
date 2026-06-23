# Kotlin Coroutines Review Notes

## Coroutine scope

- Avoid `GlobalScope` in application code.
- Use lifecycle-aware scopes on Android, such as `viewModelScope` for ViewModels.
- Keep long-running work cancellable when possible.

## Dispatchers

- Do not hardcode dispatchers in logic that should be unit tested.
- Prefer injecting dispatchers for repositories or use cases.
- Run blocking IO work on an appropriate IO dispatcher.

## Flow usage

- Prefer exposing read-only `StateFlow` or `Flow` from ViewModels.
- Avoid collecting flows repeatedly in places that can trigger duplicate work.
- Handle errors explicitly in asynchronous streams.
