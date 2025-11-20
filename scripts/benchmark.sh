#!/usr/bin/env bash
set -euo pipefail
python examples/benchmark_suite.py \
  --dataset examples/sample_pdfs \
  --engines paddle easy tesseract chandra \
  --metrics cer wer levenshtein \
  --report data/outputs/benchmark_report.csv
