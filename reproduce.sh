#!/usr/bin/env bash
# Known-answer battery (~seconds), then the DMFC spectral check if data present.
set -euo pipefail
PY=".venv/bin/python"
if [ ! -x "$PY" ]; then
    uv venv --python 3.12
    uv pip install -q -e ".[dev]"
fi
$PY -m pytest tests/ -q
F="data/000130/sub-Haydn/sub-Haydn_desc-train_ecephys.nwb"
if [ -f "$F" ]; then $PY scripts/spectral_check.py "$F"; else
    echo "DMFC data absent; fetch with: .venv/bin/dandi download DANDI:000130 -o data/"
fi
