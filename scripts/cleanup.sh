#!/usr/bin/env bash
set -euo pipefail
rm -rf data/cache/* logs/* || true
find . -type d -name "__pycache__" -exec rm -rf {} +
echo "Limpeza concluída."
