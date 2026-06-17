#!/usr/bin/env bash
# Developer install for GuardARC: editable install with dev + docs extras,
# plus pre-commit hooks. Safe to re-run.
set -euo pipefail
cd "$(dirname "$0")/.."
python -m pip install -e ".[dev,docs]"
if command -v pre-commit >/dev/null 2>&1; then
    pre-commit install
fi
echo "GuardARC dev environment ready. Run 'make test' and 'make lint'."
