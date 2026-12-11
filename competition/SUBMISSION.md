# GENESIS · opt-nemotron

Branch `opt-nemotron` in the participant's public fork.

Team lead and solo participant: @ranjeetds. The participant acknowledgment is recorded on the registered private competition branch.

## Selected evidence

Source revision `0cb0872f49701455f8cfa2604215087dea66bd78` on official base `b33183caa566f75af85d7d9d71b53f28ac91bd47`. The exact model and reference row are `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` and `nemotron-3.5-lightning-tokenization-cpu16`.

Baseline 3943047.6 and candidate 4710778.0 text-tokens/s over 3 measured repeats. See the manifest and its linked receipts for the scope, checks and limitations.

## Reproduction

```bash
python scripts/benchmarks/reference/compare.py measure nemotron-3.5-lightning-tokenization-cpu16 --root "$(mktemp -d)"
```

## Attribution and platforms

Halo and its official benchmark are upstream White Circle work. Model and dataset versions are pinned in the official reference row, under their respective upstream terms. Halo license notices are preserved. Coding agent: Codex (GPT-6).

Modal ran the CPU16 reference confirmation on isolated 16-core workers, with interleaved base and candidate processes and recorded digests and launch checks.
