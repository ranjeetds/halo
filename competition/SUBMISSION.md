# GENESIS · opt-hf

Branch `opt-hf` in the participant's public fork.

Team lead and solo participant: @ranjeetds. The participant acknowledgment is recorded on the registered private competition branch.

## Selected evidence

Source revision `cc1d279c189aa3c303fbc07420a7448a96a9adcf` on official base `b33183caa566f75af85d7d9d71b53f28ac91bd47`. The exact model and reference row are `Qwen/Qwen3-4B-Instruct-2507` and `qwen3-4b-tokenization-cpu16`.

Baseline 3161640.1 and candidate 3598997.0 text-tokens/s over 3 measured repeats. See the manifest and its linked receipts for the scope, checks and limitations.

## Reproduction

```bash
python scripts/benchmarks/reference/compare.py measure qwen3-4b-tokenization-cpu16 --root "$(mktemp -d)"
```

## Attribution and platforms

Halo and its official benchmark are upstream White Circle work. Model and dataset versions are pinned in the official reference row, under their respective upstream terms. Halo license notices are preserved. Coding agent: Codex (GPT-6).

Modal ran the CPU16 reference confirmation on isolated 16-core workers, with interleaved base and candidate processes and recorded digests and launch checks.

### Official CPU allocation

CPU-only allocation. See every official result and confirmation under competition/e010-evidence. Modal CPU-only x86_64 allocation, vendor ID AuthenticAMD, 16 vCPUs and 16 map workers. Recorded CPU affinity [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]. Python 3.12.3, datasets 5.0.1, PyArrow 24.0.0, tokenizers 0.23.1, transformers 5.24.1. Physical SKU was unavailable. See competition/e014-independent/cpu.txt and result.json.
