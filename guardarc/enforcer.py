"""Enforcer -- the destructive layer, isolated behind a narrow interface.

On an offender decision, executes the graduated sequence:

1. ``SIGSTOP`` the PID -- stop growth (reversible).
2. ``ss --kill`` the PID's **excess** sockets to the server, down to a safe
   floor -- relieve the server *without* killing the job (``SIGSTOP`` alone does
   not close already-open connections, and those are the actual overload).
3. Alert (handled by the caller via :mod:`guardarc.alert_sink`).
4. ``SIGCONT`` after a cooldown so the client reconnects gracefully.

Diffuse case (total over hard cap, no single offender): freeze the top
contributors iteratively until the total drops under cap.

Safety invariants (non-negotiable, enforced here and covered by tests):

* All signalling/teardown is **strictly by PID** -- never ``pkill -f <pattern>``
  (self-kill footgun; exit code 144 observed during the incident).
* The Enforcer **refuses to act on its own PID** (and registered helper PIDs).
"""

from __future__ import annotations

import os

from guardarc.common import get_logger

logger = get_logger(__name__)

#: PIDs the Enforcer must never signal or tear down -- itself, plus any helpers.
PROTECTED_PIDS: set[int] = {os.getpid()}


def is_protected(pid: int) -> bool:
    """Return True if *pid* must never be signalled (self-exclusion guarantee)."""
    return pid in PROTECTED_PIDS or pid == os.getpid()


def freeze(pid: int) -> None:
    """``SIGSTOP`` *pid* to stop connection growth. Refuses protected PIDs."""
    raise NotImplementedError("Enforcer.freeze pending build")


def kill_excess_sockets(pid: int, peer_ip: str, port: int, safe_floor: int) -> int:
    """Tear down *pid*'s excess sockets to ``peer_ip:port`` down to *safe_floor*.

    Returns the number of sockets closed. Uses ``ss --kill`` filtered strictly by
    the target peer and owning PID. TODO(design): safe_floor value is a PRD open
    question.
    """
    raise NotImplementedError("Enforcer.kill_excess_sockets pending build")


def resume(pid: int) -> None:
    """``SIGCONT`` *pid* after the cooldown."""
    raise NotImplementedError("Enforcer.resume pending build")
