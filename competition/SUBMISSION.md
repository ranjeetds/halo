# GENESIS · opt-nemotron

Category: `data-processing`

Public submission branch `ranjeetds/halo:opt-nemotron`.

Team lead and solo participant: @ranjeetds.

## Selected evidence

Measured production revision `55c30ad90cd76518b296de066a9180d8b4d43a82` on official base `b33183caa566f75af85d7d9d71b53f28ac91bd47`. The selected row is `nemotron-3.5-lightning-data-processing-cpu16` for `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`.

The guarded x86-64 native path fuses packed-data preparation while preserving Halo's ordered output. The unchanged official kit recorded 3255.8 to 7652.9 rows/s (+135.05%) on five cold launches per side with discarded warmups. Whole-launch medians fell from 49.2 to 27.8 seconds. All official checks passed and packed IPC bytes matched. See `competition/genesis/x9/nemotron/verified.json` and its raw receipt archive.

## Reproduction

Use the official Halo 1.3.0 Blackwell image and 16 pinned CPUs. The command loads the prebuilt library inside timed preparation and installs nothing.

```bash
sh -c 'set -eu; unset HALO_X_BFD_BITSET HALO_X_TOKEN_BUFFER HALO_X_TOKEN_BUFFER_LIB; unset HALO_X5_LOCAL_MAP_PAYLOAD; export HALO_X_TOKEN_BUFFER=ids HALO_X_TOKEN_BUFFER_LIB="$PWD/competition/genesis/x-opt/native.so"; exec python scripts/benchmarks/reference/compare.py measure nemotron-3.5-lightning-data-processing-cpu16 --root "$(mktemp -d)"'
```

## Attribution and platforms

White Circle supplies Halo and the benchmark kit. NVIDIA supplies the model and Hugging Face publishes FineWeb-Edu. The native library's source, lockfile, build command, licenses and attribution are under `competition/genesis/x-opt/build`. Modal hosted the interleaved CPU16 runs. Codex assisted with implementation and qualification. The physical CPU SKU was unavailable. The measurements cover preparation and whole launch. The native implementation builds on [Hugging Face Tokenizers 0.23.1](https://github.com/huggingface/tokenizers/tree/v0.23.1) under Apache-2.0.

## Acknowledgment

- Rules read and accepted by: @ranjeetds, 2026-12-05
