"""NftRateCap -- the always-on, kernel-enforced preventive backstop.

Installs/removes a named ``nftables`` rule per server that limits the rate of
**new** outbound connections to ``server:port`` (conceptually mirroring sshd's
``MaxStartups``). Independent of the poller: it survives the poller crashing and
hard-stops a connection storm at the source regardless of attribution accuracy
or poll timing.

Requires root (all GuardARC users have sudo on their own machines). This is a
thin, well-tested wrapper over the ``nft`` CLI; the rule-string construction is
unit-tested even though installing it needs a real kernel.

.. note::
   The concrete rate/burst numbers are an open design question (PRD #1).
"""

from __future__ import annotations

from guardarc.common import get_logger

logger = get_logger(__name__)

#: nftables table GuardARC owns; removing it cleanly removes all our rules.
TABLE_NAME = "guardarc"


def build_rule(peer_ip: str, port: int, rate_per_sec: int, burst: int) -> str:
    """Return the nft rule string limiting new conns to ``peer_ip:port``.

    Pure string construction so it can be unit-tested without root.
    TODO(design): finalize rate_per_sec/burst (PRD open question #1).
    """
    raise NotImplementedError("NftRateCap.build_rule pending rate decisions")


def install(*args, **kwargs) -> None:
    """Install the standing rate-cap rule(s). Idempotent."""
    raise NotImplementedError("NftRateCap.install pending build")


def remove(*args, **kwargs) -> None:
    """Remove GuardARC's nft table cleanly."""
    raise NotImplementedError("NftRateCap.remove pending build")
