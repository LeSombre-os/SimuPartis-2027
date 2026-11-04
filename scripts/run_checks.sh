#!/usr/bin/env bash
set -e

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if [ -x "$ROOT/.venv/bin/python" ]; then
  PY="$ROOT/.venv/bin/python"
elif [ -x "$HOME/.venvs/SimuPartis/bin/python" ]; then
  PY="$HOME/.venvs/SimuPartis/bin/python"
else
  PY="python3"
fi

# 1. py_compile on all *.py
while IFS= read -r -d '' f; do
  "$PY" -m py_compile "$f"
done < <(find . -name '*.py' -print0)

# 2. functional tests
"$PY" test_all_partis.py
"$PY" test_votes.py
"$PY" test_reliability.py
"$PY" tests/test_engine_caps.py
"$PY" tests/test_engine_invariants.py

# 3. minimal AppTest launch check
"$PY" -c "from streamlit.testing.v1 import AppTest; at=AppTest.from_file('app.py'); at.run(); assert not at.exception; print('AppTest OK')"
