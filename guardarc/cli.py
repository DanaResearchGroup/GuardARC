"""GuardARC command-line entry point.

Exposes the ``guardarc`` console script. Subcommands (run/status/enable-nft/
disable-nft) are stubbed until the design questions are resolved; ``--version``
and ``--help`` work today so the package is installable and testable.
"""

from __future__ import annotations

import argparse
import sys

from guardarc.common import VERSION


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="guardarc",
        description="Host-level guardrail against outgoing-SSH connection leaks.",
    )
    parser.add_argument("--version", action="version", version=f"GuardARC {VERSION}")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("run", help="run the always-on guard loop")
    sub.add_parser("status", help="show current per-server counts and PID attribution")
    sub.add_parser("enable-nft", help="install the standing nft rate-cap")
    sub.add_parser("disable-nft", help="remove the standing nft rate-cap")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
        return 0
    print(f"guardarc {args.command}: not yet implemented (see docs/PRD.md)", file=sys.stderr)
    return 2


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
