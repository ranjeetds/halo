# GENESIS · opt-gpt-oss

Team lead: @ranjeetds. Solo submission on public branch `opt-gpt-oss`.

## What changed

The selected implementation reads UTF-8 text from Arrow buffers and writes token IDs directly into a contiguous output buffer. After normalization and pre-tokenization, byte-pair encoding emits IDs without building a full token alignment for each input. The native path runs only for supported tokenizer configurations. Other configurations use Halo's original path. Packing is unchanged.

## Selected result

Measured production revision `31a83cdeab74b8d068289bbc1167e2116410054b` against `b33183caa566f75af85d7d9d71b53f28ac91bd47` on `gpt-oss-20b-tokenization-cpu16`. The benchmark used `openai/gpt-oss-20b` at `6cee5e81ee83917806bbde320786a8fb61efebee` and the FineWeb-Edu `sample-10BT` subset.

On 16 pinned CPUs, throughput rose from 1,401,675.3 to 2,751,523.1 text-tokens/s (+96.30%). Median time from launch to exit fell from 106.0 to 67.0 seconds. The kit discarded one warm-up per side and measured three interleaved launches per side. Inputs, ordered batch digests, cold launches and whole-launch checks passed. These measurements cover CPU tokenization and launch time only.

## Reproduction

Use Halo 1.3.0 on Linux x86-64. Run this command from the repository root on each revision. The candidate loads the bundled library during preparation.

```bash
sh -c 'unset HALO_X_TOKEN_BUFFER HALO_X_TOKEN_BUFFER_LIB HALO_X_BFD_BITSET; export HALO_X_TOKEN_BUFFER=ids HALO_X_TOKEN_BUFFER_LIB="$PWD/competition/genesis/x-opt/native.so"; exec python scripts/benchmarks/reference/compare.py measure gpt-oss-20b-tokenization-cpu16 --timeout 225 --root "$(mktemp -d)"'
```

[Selected official receipt](genesis/x-opt/gpt-oss-20b-tokenization-cpu16.json) · [Build instructions and notices](genesis/x-opt/build/README.md)

## Attribution and limits

Hugging Face Jobs hosted the selected CPU16 work. Modal supported earlier comparisons. White Circle supplied Halo and its reference kit. The shared Qwen and GPT-OSS implementation builds on [Hugging Face Tokenizers 0.23.1](https://github.com/huggingface/tokenizers/tree/v0.23.1) under Apache-2.0. The native path requires a compatible tokenizer and library. The submission makes no claim about GPU training speed.

## Acknowledgment

- Rules read and accepted by: @ranjeetds, 2026-12-05
