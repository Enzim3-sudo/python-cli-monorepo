#!/usr/bin/env bash
set -euo pipefail

ROOT_PYTEST_CMD="PYTHONPATH=. .venv_tmp/bin/pytest -q tests --maxfail=1"
SUB_PYTEST_CMD="(cd copilot-worktrees/python-cli/enzim3-sudo-improved-train && PYTHONPATH=src ../../../.venv_tmp/bin/pytest -q --maxfail=1)"

echo "== Running root tests =="
eval "$ROOT_PYTEST_CMD" || ROOT_RC=$?
ROOT_RC=${ROOT_RC:-0}

echo "== Running subproject tests =="
eval "$SUB_PYTEST_CMD" || SUB_RC=$?
SUB_RC=${SUB_RC:-0}

if [ "$ROOT_RC" -ne 0 ] || [ "$SUB_RC" -ne 0 ]; then
  echo "One or more test suites failed: root=$ROOT_RC sub=$SUB_RC"
  exit 1
fi

echo "All test suites passed"
