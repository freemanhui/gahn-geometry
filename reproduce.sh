#!/usr/bin/env bash
# Known-answer battery; optional archived figures or DMFC spectral check.
set -euo pipefail
cd "$(dirname "$0")"
uv sync --locked --extra dev
PY=".venv/bin/python"
$PY -m pytest tests/ -q
case "${1:---tests}" in
    --tests) exit 0 ;;
    --figures) $PY scripts/figures.py; exit 0 ;;
    --dmfc) ;;
    *) echo "Usage: $0 [--tests|--figures|--dmfc]" >&2; exit 2 ;;
esac
F="data/000130/sub-Haydn/sub-Haydn_desc-train_ecephys.nwb"
if [ -f "$F" ]; then $PY scripts/spectral_check.py "$F"; else
    echo "DMFC data absent; fetch with: .venv/bin/dandi download DANDI:000130 -o data/"
    exit 1
fi
