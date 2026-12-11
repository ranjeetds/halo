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
