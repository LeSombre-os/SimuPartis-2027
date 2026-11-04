#!/bin/bash
# Lanceur Linux : streamlit + libération du port + onglet d'onboarding
cd "$(dirname "$0")"
if [ -x "$HOME/.venvs/SimuPartis/bin/python" ]; then
  PY="$HOME/.venvs/SimuPartis/bin/python"
else
  PY="python3"
fi
# libérer une ancienne instance locale (sans se tuer soi-même)
pkill -f "[s]treamlit run app.py" 2>/dev/null || true
sleep 0.5
PORT=8501
echo "SimuPartis -> http://localhost:$PORT"
printf '\n' | "$PY" -m streamlit run app.py --server.port "$PORT" --browser.gatherUsageStats false
