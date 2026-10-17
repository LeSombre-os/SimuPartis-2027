#!/bin/bash
cd "$(dirname "$0")"
if [ -x "$HOME/.venvs/SimuPartis/bin/python" ]; then
  exec "$HOME/.venvs/SimuPartis/bin/python" -m streamlit run app.py
else
  exec python3 -m streamlit run app.py
fi
