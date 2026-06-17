"""Config -- load and validate per-server guardrail settings (YAML).

Settings are a declarative **YAML** file (see ``settings.example.yaml``). YAML is
deliberate: GuardARC runs as root, so it must never *execute* a settings file --
a Python ``settings.py`` would be a root code-exec surface. The live daemon only
ever reads data.

Reload is **per-server granular** and driven by ``SIGHUP``: the new file is
validated first, and if invalid the running settings are kept and an alert is
sent (a bad edit never takes the guard down). Otherwise the loader diffs old vs
new and the Guardian applies only the deltas -- add/remove a server's watch and
nft rule, update thresholds in place -- without disturbing in-flight enforcement
state (e.g. a frozen PID mid-cooldown).

The server list may optionally be *seeded* once from ARC's ``~/.arc/settings.py``
``servers`` dict at config-generation time (never imported by the live daemon).
GuardARC also works for non-ARC SSH via its own config, so it does not depend on
ARC being installed.

Default threshold values (sized for ~10 ARC sessions at peak) live in
``settings.example.yaml``; this module defines the schema and validates it.
"""

from __future__ import annotations

from dataclasses import dataclass

from guardarc.common import DEFAULT_SSH_PORT


@dataclass
class ServerConfig:
    """Guardrail settings for a single remote server (mirrors settings.example.yaml)."""

    name: str
    host: str  # hostname or IP; GuardARC resolves to IP for `ss` matching
    port: int = DEFAULT_SSH_PORT
    action: str = "freeze+teardown"  # "alert" | "freeze" | "freeze+teardown"
    # Bully Guard thresholds
    per_pid_hard_cap: int = 8
    per_pid_burst: int = 5
    per_pid_burst_window_sec: int = 10
    total_soft_cap: int = 30
    total_hard_cap: int = 50
    safe_floor: int = 2
    cooldown_sec: int = 120
    # Standing nft rate-cap
    nft_enabled: bool = True
    nft_rate_per_sec: int = 10
    nft_burst: int = 20
    # Cooperative broker (shared concurrency budget, kept below total_hard_cap)
    broker_enabled: bool = True
    broker_budget: int = 20


@dataclass
class Settings:
    """Top-level GuardARC settings: globals + a list of servers."""

    servers: list[ServerConfig]
    poll_interval_sec: int = 30
    slack_helper: str = "/home/alon/.claude/bin/cc-slack-post.py"
    default_action: str = "freeze+teardown"
    broker_socket: str = "$XDG_RUNTIME_DIR/guardarc.sock"
    broker_acquire_timeout_sec: int = 60
    broker_pending_ttl_sec: int = 30


def load(*args, **kwargs) -> Settings:
    """Load + validate the YAML settings file into a :class:`Settings`.

    TODO(build): parse YAML, apply per-server defaults, validate. Raises a clear
    error on invalid input so the SIGHUP handler can keep the old settings.
    """
    raise NotImplementedError("Config.load pending build")


def diff(old: Settings, new: Settings):  # noqa: ANN201 - shape TBD
    """Return the per-server delta (added / removed / changed) for granular reload.

    TODO(build): drives the Guardian's in-place reload without disturbing
    in-flight enforcement state.
    """
    raise NotImplementedError("Config.diff pending build")


def seed_from_arc_settings(*args, **kwargs) -> list[ServerConfig]:
    """Seed a server list from ARC's ``~/.arc/settings.py`` ``servers`` dict.

    A one-shot generation helper, never called by the live daemon.
    """
    raise NotImplementedError("Config.seed_from_arc_settings pending build")
