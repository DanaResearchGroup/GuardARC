# Contributing to GuardARC

Thanks for helping keep our clusters alive. GuardARC is small, safety-critical,
and shared across the research group, so a few rules keep it trustworthy.

## Development setup

```bash
git clone https://github.com/DanaResearchGroup/GuardARC.git
cd GuardARC
make install-dev      # editable install + dev deps + pre-commit hooks
make test             # pytest with coverage
make lint             # ruff check + format check
```

## Ground rules (these encode hard-won lessons)

1. **Never make GuardARC SSH a monitored server.** All state comes from local
   `ss`. A monitor that depends on the thing it monitors will hang when that
   thing is in trouble — exactly when you need it most.
2. **Signal strictly by PID.** Never `pkill -f <pattern>` or any pattern-based
   kill — it can match the guard's own process. The Enforcer's self-exclusion
   test exists for this reason; don't weaken it.
3. **Keep the hot path featherweight.** The poll loop must not become a load
   source. No heavy deps in the runtime path; the stdlib + `ss`/`nft` CLIs.
4. **Thresholds are config, not constants.** Don't hard-code cluster-specific
   numbers in code.

## Pull requests

- Branch off `main`; keep PRs to one logical change.
- Add/extend tests for any behavior change. The safety-critical modules
  (`socket_inspector`, `enforcer`, `rate_tracker`, `config`) must stay covered.
- `make lint` and `make test` must pass; CI enforces both.
- Update docs (`docs/source/`) when you change behavior or config shape.

## Reporting security-relevant issues

See [SECURITY.md](SECURITY.md). GuardARC manipulates signals and firewall rules;
treat bugs in those paths as security-sensitive.
