"""SocketInspector -- enumerate local outbound SSH connections via ``ss -tnp``.

This module is the foundation everything else rests on: it answers "how many
connections to ``server:port`` exist right now, and which PID owns each one?"
purely from **local** socket state. It **never** opens a connection to the
server (doing so is the footgun that blinded the monitor for 9 hours during the
2026-06-10 incident).

The parsing of ``ss`` output is a settled concern (not a design open-question),
so it is implemented here and unit-tested against captured fixtures. The live
``ss`` invocation is a thin, mockable wrapper around it.
"""

from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass, field

from guardarc.common import get_logger

logger = get_logger(__name__)

# Matches the users:(("python",pid=12345,fd=7)) attribution that `ss -p` appends.
_PROC_RE = re.compile(r'\(\("(?P<proc>[^"]+)",pid=(?P<pid>\d+),fd=(?P<fd>\d+)\)\)')


@dataclass(frozen=True)
class Connection:
    """A single local socket to a remote ``server:port``."""

    state: str  # e.g. "ESTAB", "SYN-SENT", "CLOSE-WAIT"
    local_addr: str
    peer_addr: str  # "ip:port"
    proc: str | None = None
    pid: int | None = None
    fds: tuple[int, ...] = field(default_factory=tuple)


def parse_ss_output(text: str) -> list[Connection]:
    """Parse the stdout of ``ss -tnp`` into :class:`Connection` records.

    Robust to the messy real-world forms: a header line, missing process
    attribution (when ``-p`` data is unavailable), and multiple ``fd`` entries
    for one PID. Lines that cannot be parsed are skipped (logged at debug).
    """
    connections: list[Connection] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("State") or line.startswith("Netid"):
            continue
        parts = line.split()
        if len(parts) < 5:
            continue
        state, _recvq, _sendq, local_addr, peer_addr = parts[:5]
        proc = pid = None
        fds: tuple[int, ...] = ()
        matches = list(_PROC_RE.finditer(line))
        if matches:
            proc = matches[0].group("proc")
            pid = int(matches[0].group("pid"))
            fds = tuple(int(m.group("fd")) for m in matches)
        connections.append(
            Connection(
                state=state,
                local_addr=local_addr,
                peer_addr=peer_addr,
                proc=proc,
                pid=pid,
                fds=fds,
            )
        )
    return connections


def connections_to(text: str, peer_ip: str, port: int) -> list[Connection]:
    """Filter parsed connections down to those whose peer is ``peer_ip:port``."""
    needle = f"{peer_ip}:{port}"
    return [c for c in parse_ss_output(text) if c.peer_addr == needle]


def query_ss() -> str:
    """Return live ``ss -tnp`` output. Thin wrapper so callers can mock it.

    Never raises on a non-zero exit; returns whatever stdout was captured.
    """
    try:
        result = subprocess.run(
            ["ss", "-tnp"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        return result.stdout
    except (OSError, subprocess.TimeoutExpired) as exc:  # pragma: no cover
        logger.warning("ss query failed: %s", exc)
        return ""
