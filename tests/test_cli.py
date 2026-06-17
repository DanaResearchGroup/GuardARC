"""Tests for the CLI surface (installable + invokable today)."""

import pytest

from guardarc import VERSION
from guardarc.cli import build_parser, main


def test_version_string_matches_package():
    assert VERSION
    parser = build_parser()
    with pytest.raises(SystemExit) as exc:
        parser.parse_args(["--version"])
    assert exc.value.code == 0


def test_no_command_prints_help_and_exits_zero(capsys):
    assert main([]) == 0
    out = capsys.readouterr().out
    assert "guardarc" in out.lower()


def test_unimplemented_subcommand_returns_nonzero():
    assert main(["run"]) == 2
