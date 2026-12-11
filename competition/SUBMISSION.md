# GENESIS · opt-gpt-oss

Branch `opt-gpt-oss` in the participant's public fork.

Team lead and solo participant: @ranjeetds. The participant acknowledgment is recorded on the registered private competition branch.

## Selected evidence

Source revision `e570272c9a5777bbed7a9e95a35044bab8dcbc84` on official base `b33183caa566f75af85d7d9d71b53f28ac91bd47`. The exact model and reference row are `openai/gpt-oss-20b` and `gpt-oss-20b-tokenization-cpu16`.

Baseline 2714332.6 and candidate 3678672.1 text-tokens/s over 3 measured repeats. See the manifest and its linked receipts for the scope, checks and limitations.

## Reproduction

```bash
python scripts/benchmarks/reference/compare.py measure gpt-oss-20b-tokenization-cpu16 --root "$(mktemp -d)"
```

## Attribution and platforms

Halo and its official benchmark are upstream White Circle work. Model and dataset versions are pinned in the official reference row, under their respective upstream terms. Halo license notices are preserved. Coding agent: Codex (GPT-6).

Modal ran the official CPU16 comparisons, with interleaved repetitions and digests, and the native gang-scheduled two-node tests.

### Official CPU allocation

Modal CPU-only x86_64 allocation, vendor ID AuthenticAMD, 16 vCPUs and 16 map workers. Recorded CPU affinity [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]. Python 3.12.3, datasets 5.0.1, PyArrow 24.0.0, tokenizers 0.23.1, transformers 5.24.1. Physical SKU was unavailable. See competition/e020-evidence/stock/cpu.txt and result.json.
