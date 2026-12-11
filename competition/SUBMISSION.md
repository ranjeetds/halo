# GENESIS · opt-gemma

Branch `opt-gemma` in the participant's public fork.

Team lead and solo participant: @ranjeetds. The participant acknowledgment is recorded on the registered private competition branch.

## Selected evidence

Source revision `0f7ba27d9a99835c15f77f5ce6ee46fcd975e339` on official base `b33183caa566f75af85d7d9d71b53f28ac91bd47`. The exact model and reference row are `google/gemma-4-26B-A4B-it` and `gemma4-26b-a4b-data-processing-cpu16`.

Baseline 2075.7 and candidate 2696.1 rows/s over 3 measured repeats. See the manifest and its linked receipts for the scope, checks and limitations.

## Reproduction

```bash
python scripts/benchmarks/reference/compare.py measure gemma4-26b-a4b-data-processing-cpu16 --root "$(mktemp -d)"
```

## Attribution and platforms

Halo and its official benchmark are upstream White Circle work. Model and dataset versions are pinned in the official reference row, under their respective upstream terms. Halo license notices are preserved. Coding agent: Codex (GPT-6).

Modal ran the official CPU16 comparisons, with interleaved repetitions and digests, and the native gang-scheduled two-node tests.

### Official CPU allocation

Modal CPU-only x86_64 allocation, vendor ID AuthenticAMD, 16 vCPUs and 16 map workers. Recorded CPU affinity [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]. Python 3.12.3, datasets 5.0.1, PyArrow 24.0.0, tokenizers 0.23.1, transformers 5.24.1. Physical SKU was unavailable. See competition/e020-evidence/stock/cpu.txt and result.json.
