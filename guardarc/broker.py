"""Broker -- the cooperative, application-layer gate.

Cooperating clients (ARC via opt-in ``ssh.py`` mods, and therefore T3) ask the
Broker for permission *before* opening an SSH connection and back off gracefully
when denied -- yielding zero lost work for well-behaved clients. Best-effort
only: anything that does not opt in (ad-hoc ``ssh``, ``scp``, scripts) bypasses
it, which is why the Bully Guard and nft Rate-Cap exist.

Resolved protocol
-----------------

* **Transport:** a Unix domain socket at ``$XDG_RUNTIME_DIR/guardarc.sock``.
* **Budget:** a per-server *shared concurrency budget* (one token pool across all
  cooperating clients), set deliberately **below** the Bully Guard's
  ``total_hard_cap`` so cooperating clients self-limit before the guard ever
  fires. This is also the diffuse-case coordination: many instances drawing from
  one pool cannot cumulatively breach.
* **Denial:** :func:`acquire` **blocks until a slot frees or a timeout elapses**;
  the client then backs off and retries. Waiting politely is the whole point.
* **Accounting (ground truth):** the Broker does **not** trust ``release`` calls.
  It reconciles its budget against actual ``ss`` socket state -- the same local
  truth the Bully Guard reads, via the shared
  :mod:`guardarc.socket_inspector`. :func:`acquire`/:func:`release` are *hints*
  that speed reconciliation; the real count is grounded in reality, so a crashed
  client can never leak the budget. A granted-but-not-yet-connected slot is held
  as a **pending lease with a short TTL**; once the socket appears, ``ss``
  reconciliation owns its lifetime.
"""

from __future__ import annotations

from guardarc.common import get_logger

logger = get_logger(__name__)


def acquire(*args, **kwargs):
    """Client asks for a slot to ``server``; block until granted or timeout.

    Returns a (pending) lease on grant. TODO(build): Unix-socket server loop,
    per-server token pool, block-with-timeout semantics.
    """
    raise NotImplementedError("Broker.acquire pending build")


def release(*args, **kwargs):
    """Advisory hint that a connection closed; speeds reconciliation (not trusted)."""
    raise NotImplementedError("Broker.release pending build")


def reconcile(*args, **kwargs):
    """Re-derive each server's in-use count from `ss` ground truth.

    Reclaims slots whose sockets no longer exist (crashed/forgetful clients) and
    expires pending leases past their TTL. This is what keeps the budget honest.
    """
    raise NotImplementedError("Broker.reconcile pending build")
