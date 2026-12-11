# GENESIS · opt-gemma

Branch `opt-gemma` in the participant’s public fork. Team lead and solo participant @ranjeetds. The participant acknowledgment is recorded on the registered private competition branch.

A guarded native IDs-only Arrow path and exact active-edge merge scheduler accelerate certified Gemma tokenizers. Stock normalization, special-token handling and BFD remain in use. The pinned row is `gemma4-26b-a4b-data-processing-cpu16` on official base `b33183caa566f75af85d7d9d71b53f28ac91bd47`.

The manifest records 3197.3 to 5515.7 rows/s across three measured repeats. The companion writeup covers the independent confirmation and the comparison against the previous selection.

## Reproduction

```sh
sh -c 'set -eu; unset HALO_X_TOKEN_BUFFER HALO_X_TOKEN_BUFFER_LIB HALO_X_BFD_BITSET; artifact="$PWD/competition/genesis/native/tournament.so"; if [ "$(uname -s)" = Linux ] && [ "$(uname -m)" = x86_64 ] && [ -r "$artifact" ]; then export HALO_X_TOKEN_BUFFER=ids HALO_X_TOKEN_BUFFER_LIB="$artifact"; fi; export HF_HUB_DISABLE_IMPLICIT_TOKEN=1; exec python scripts/benchmarks/reference/compare.py measure gemma4-26b-a4b-data-processing-cpu16 --root "$(mktemp -d)"'
```

Modal supplied both independent CPU16 environments. Halo and its benchmark are upstream White Circle work. The bundled library builds on Hugging Face Tokenizers and includes dependency notices. Only certified tokenizer wrappers on compatible Linux x86-64 use the native path. The result measures CPU data preparation.
