# Changelog

All notable changes to GuardARC are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/), and the project adheres to
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Repository scaffold: package layout, CI (lint + test matrix), codecov, ruff,
  pre-commit, Sphinx docs, MIT license, hygiene files.
- `SocketInspector`: parse `ss -tnp` into per-PID/per-server connection records
  (implemented + tested).
- Deep-module skeletons with documented interfaces: `RateTracker`, `Enforcer`
  (with the self-exclusion safety guarantee + tests), `NftRateCap`, `Broker`,
  `AlertSink`, `Config`, `Guardian`.
- `guardarc` CLI surface (`--version`, `run`, `status`, `enable-nft`,
  `disable-nft`).

### Pending design decisions
- Enforcement thresholds (soft/hard caps, burst rate, nft rate/burst, safe-floor,
  cooldown).
- Broker protocol (transport, budget semantics, denial behavior, lease release).
