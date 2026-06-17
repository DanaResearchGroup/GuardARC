---
name: Feature request
about: Suggest an enhancement to GuardARC
title: "[FEATURE] "
labels: enhancement
---

**Problem**
What gap or risk are you trying to address? (e.g. a leak signature GuardARC
doesn't catch, a new server/protocol, a new enforcement action.)

**Proposed solution**
What you'd like GuardARC to do.

**Safety considerations**
Does this touch the enforcement path (signals, `ss --kill`, `nft`) or the
never-SSH-the-server / by-PID-only / self-exclusion invariants? Explain how the
proposal preserves them.

**Alternatives considered**
