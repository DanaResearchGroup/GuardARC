"""GuardARC — a host-level guardrail against outgoing-SSH connection leaks.

GuardARC enforces sane limits on outgoing SSH connections from a workstation to
configured remote servers, so that a runaway client (ARC or otherwise) can never
again overwhelm a shared cluster's ``sshd``.

It is built as three independent controls (weakest-trust to strongest-guarantee):

1. **Gated Broker** -- cooperating clients ask permission before connecting and
   back off gracefully (zero lost work). Best-effort only.
2. **Bully Guard** -- a local poller that attributes connections to PIDs and, on
   a misbehaving PID, ``SIGSTOP`` s it, tears down its excess sockets to relieve
   the server, alerts, and ``SIGCONT`` s after a cooldown. Trusts no client.
3. **Standing nft Rate-Cap** -- an always-on kernel rule limiting the rate of new
   outbound connections to ``server:port``. Independent of the poller.

See ``docs/`` for the architecture and the design rationale.
"""

from guardarc.common import VERSION

__version__ = VERSION
__all__ = ["VERSION", "__version__"]
