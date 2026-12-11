#!/usr/bin/env bash
set -euo pipefail
: "${ADAPTER:?Set ADAPTER to the exact downloaded adapter directory}"
: "${OUTPUT_DIR:?Set OUTPUT_DIR to a new directory}"
mkdir "$OUTPUT_DIR"
for seed in 13877 209179 592389; do
  python research/e021/gemma_release/evaluate.py --arm base --seed "$seed" > "$OUTPUT_DIR/base-$seed.jsonl"
  python research/e021/gemma_release/evaluate.py --arm adapter --seed "$seed" --adapter "$ADAPTER" > "$OUTPUT_DIR/adapter-$seed.jsonl"
done
