## Summary

What does this PR change and why?

## Checklist

- [ ] `make lint` passes (ruff check + format)
- [ ] `make test` passes; new/changed behavior is covered by tests
- [ ] Docs updated (`docs/source/`) if behavior or config shape changed
- [ ] CHANGELOG updated under `[Unreleased]`

## Safety review (required for enforcement-path changes)

- [ ] Does **not** make GuardARC SSH a monitored server
- [ ] Signals/teardown remain **strictly by PID** (no pattern-based kills)
- [ ] Self-exclusion of the guard's own PID preserved
- [ ] Hot path stays lightweight (no heavy runtime deps)
