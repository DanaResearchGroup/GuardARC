"""Guardian -- the thin orchestrator poll loop.

Wires the deep modules together::

    SocketInspector -> RateTracker -> (decision) -> Enforcer + AlertSink

Most logic lives in the deep modules; the Guardian only sequences them on a
lightweight interval (~15-60 s) and owns the always-on lifecycle (install the
nft Rate-Cap on start, remove it on stop). It must never become a load source
and must never SSH a monitored server.
"""

from __future__ import annotations

from guardarc.common import get_logger

logger = get_logger(__name__)


def run(*args, **kwargs) -> None:
    """Run the guard loop until stopped.

    TODO(build): compose Inspector/RateTracker/Enforcer/AlertSink once the open
    design questions (thresholds, broker protocol) are resolved.
    """
    raise NotImplementedError("Guardian.run pending build")
