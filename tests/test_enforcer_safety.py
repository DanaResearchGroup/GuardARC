"""Tests for the Enforcer's safety invariants.

The self-exclusion guarantee is the most safety-critical behavior in GuardARC:
the guard must never signal its own PID (the self-kill footgun that produced exit
code 144 during the incident). This is testable today even though the destructive
actions themselves are pending build.
"""

import os

from guardarc import enforcer


def test_own_pid_is_protected():
    assert enforcer.is_protected(os.getpid())


def test_registered_helper_pids_are_protected():
    enforcer.PROTECTED_PIDS.add(424242)
    try:
        assert enforcer.is_protected(424242)
    finally:
        enforcer.PROTECTED_PIDS.discard(424242)


def test_unrelated_pid_is_not_protected():
    # A PID that is neither ours nor registered is fair game for enforcement.
    assert not enforcer.is_protected(1)
