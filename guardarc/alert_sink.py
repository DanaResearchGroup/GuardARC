"""AlertSink -- the single place that formats and sends GuardARC alerts.

Alerts go through the existing Slack helper
``/home/alon/.claude/bin/cc-slack-post.py "<msg>" [thread_ts]`` (posts to
``#cc-comm`` as the bot; allowlisted, unattended-safe). No inline ``curl``.

The helper path is configurable so other group members can point at their own
notifier; if it is absent, alerts degrade to a log line (never raise -- an alert
failure must not crash the guard).
"""

from __future__ import annotations

import shutil
import subprocess

from guardarc.common import get_logger

logger = get_logger(__name__)

DEFAULT_SLACK_HELPER = "/home/alon/.claude/bin/cc-slack-post.py"


def send(message: str, *, helper: str = DEFAULT_SLACK_HELPER, thread_ts: str | None = None) -> bool:
    """Send *message* via the Slack helper. Returns True on success.

    Never raises: a notification failure must not take down the guard.
    """
    if not shutil.which(helper) and not _is_executable(helper):
        logger.warning("Slack helper %s unavailable; alert logged only: %s", helper, message)
        return False
    cmd = [helper, message]
    if thread_ts:
        cmd.append(thread_ts)
    try:
        subprocess.run(cmd, timeout=20, check=False)
        return True
    except (OSError, subprocess.TimeoutExpired) as exc:
        logger.warning("Slack alert failed (%s); message was: %s", exc, message)
        return False


def _is_executable(path: str) -> bool:
    import os

    return os.path.isfile(path) and os.access(path, os.X_OK)
