# GENESIS · opt-meta

Branch `opt-meta` in the participant's public fork.

Team lead and solo participant: @ranjeetds. The participant acknowledgment is recorded on the registered private competition branch.

## Selected evidence

Source revision `9c4554f03f3f7cc0ba131a3e8d5e68ad2825e16d` on official base `b33183caa566f75af85d7d9d71b53f28ac91bd47`. The exact model and reference row are `meta-models/Muse-Glimmer-30B` and `muse-glimmer-30b-tokenization-cpu16`.

Baseline 2936458.4 and candidate 4417384.2 text-tokens/s over 3 measured repeats. See the manifest and its linked receipts for the scope, checks and limitations.

## Reproduction

```bash
python scripts/benchmarks/reference/compare.py measure muse-glimmer-30b-tokenization-cpu16 --root "$(mktemp -d)"
```

## Attribution and platforms

Halo and its official benchmark are upstream White Circle work. Model and dataset versions are pinned in the official reference row, under their respective upstream terms. Halo license notices are preserved. Coding agent: Codex (GPT-6).

Modal ran the official CPU16 comparisons, with interleaved repetitions and digests, and the native gang-scheduled two-node tests.

### Official CPU allocation

Modal CPU-only x86_64 allocation, vendor ID AuthenticAMD, 16 vCPUs and 16 map workers. Recorded CPU affinity [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]. Python 3.12.3, datasets 5.0.1, PyArrow 24.0.0, tokenizers 0.23.1, transformers 5.24.1. Physical SKU was unavailable. See competition/e020-evidence/stock/cpu.txt and result.json.
