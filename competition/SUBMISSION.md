# GENESIS · opt-mistral

Branch `opt-mistral` in the participant's public fork.

Team lead and solo participant: @ranjeetds. The participant acknowledgment is recorded on the registered private competition branch.

## Selected evidence

Source revision `65c98b44f0ebf6c0bf080593df2c49dc975e9a0f` on official base `b33183caa566f75af85d7d9d71b53f28ac91bd47`. The exact model and reference row are `mistralai/Mistral-Small-4-119B-2603` and `mistral-small-4-data-processing-cpu16`.

Baseline 4236.9 and candidate 5490.6 rows/s over 3 measured repeats. See the manifest and its linked receipts for the scope, checks and limitations.

## Reproduction

```bash
python scripts/benchmarks/reference/compare.py measure mistral-small-4-data-processing-cpu16 --root "$(mktemp -d)"
```

## Attribution and platforms

Halo and its official benchmark are upstream White Circle work. Model and dataset versions are pinned in the official reference row, under their respective upstream terms. Halo license notices are preserved. Coding agent: Codex (GPT-6).

Modal ran the CPU16 reference confirmation on isolated 16-core workers, with interleaved base and candidate processes and recorded digests and launch checks.

### Official CPU allocation

Modal CPU-only x86_64 allocation, vendor ID AuthenticAMD, 16 vCPUs and 16 map workers. Recorded CPU affinity [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]. Python 3.12.3, datasets 5.0.1, PyArrow 24.0.0, tokenizers 0.23.1, transformers 5.24.1. Physical SKU was unavailable. See competition/e014-independent/cpu.txt and result.json.
