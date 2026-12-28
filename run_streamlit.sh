#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
if [ -x ".venv/bin/python" ]; then
  PY=".venv/bin/python"
elif [ -x "../.venv/bin/python" ]; then
  PY="../.venv/bin/python"
else
  PY="python3"
fi
echo "Launching Lohith's AI Portfolio & Digital Twin at http://localhost:8501 ..."
exec "$PY" -m streamlit run app.py --server.port 8501
