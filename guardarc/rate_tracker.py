"""RateTracker -- turn a stream of count snapshots into threshold decisions.

Given timestamped per-server connection counts, report the current count, the
growth rate (leak signature), and which threshold -- soft (warn), hard (act), or
burst (act) -- is crossed. Pure function of its inputs: no I/O, deterministic,
unit-tested against crafted time-series.

.. note::
   The concrete threshold *values* (soft/hard caps, burst rate) are an open
   design question (see ``docs/PRD.md``). This module takes them as inputs; it
   does not hard-code guesses.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Severity(str, Enum):
    """Outcome of evaluating a snapshot against the configured thresholds."""

    OK = "ok"
    SOFT = "soft"  # warn only
    HARD = "hard"  # act
    BURST = "burst"  # act (rate-of-change leak signature)


@dataclass
class Thresholds:
    """Per-server thresholds. Values come from config; see the PRD open questions."""

    soft_cap: int
    hard_cap: int
    burst_per_min: int


def evaluate(*args, **kwargs) -> Severity:  # noqa: D401 - stub
    """Evaluate the latest snapshot against thresholds and history.

    TODO(design): implement once thresholds are fixed (PRD open question #1).
    Will return the highest-severity condition met (BURST/HARD > SOFT > OK).
    """
    raise NotImplementedError("RateTracker.evaluate pending threshold decisions")
