"""Shared constants and helpers for GuardARC.

The version string lives here (single source of truth) and is read dynamically by
``pyproject.toml`` and the Sphinx docs, mirroring the ARC/T3 convention.
"""

import logging
import os

VERSION = "0.1.0"

#: Default TCP port GuardARC watches when a server config omits one.
DEFAULT_SSH_PORT = 22

#: Environment variable pointing at an alternative config file.
CONFIG_ENV_VAR = "GUARDARC_CONFIG"


def get_logger(name: str = "guardarc") -> logging.Logger:
    """Return a configured GuardARC logger.

    Logs go to stderr by default; the daemon additionally attaches a rotating
    file handler (see :mod:`guardarc.guardian`). Kept deliberately tiny so the
    poll loop never becomes a load source.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s"))
        logger.addHandler(handler)
        logger.setLevel(os.environ.get("GUARDARC_LOG_LEVEL", "INFO"))
    return logger
