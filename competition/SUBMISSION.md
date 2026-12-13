# GENESIS · opt-meta

Team lead: @ranjeetds. Solo entry on the public branch opt-meta. The participant acknowledgment remains on the registered private branch.

Consume original regex boundaries in Rust and feed byte-level text directly into the existing BPE ID path. Keep added-token handling, fallback routing and packed order.

## Measurements

- Initial muse-glimmer-30b-tokenization-cpu16 · 1,469,998.1 → 4,739,038.5 text-tokens/s (+222.38%).
- Confirmation muse-glimmer-30b-tokenization-cpu16 · 1,333,519.7 → 4,503,204.1 text-tokens/s (+237.69%).

Same-host paired ratios against the incumbent in reverse orders were 2.063× and 2.566×.

```bash
sh -c 'set -eu; unset HALO_X_BFD_BITSET; export HALO_X5_LOCAL_MAP_PAYLOAD=0 HALO_X_TOKEN_BUFFER=auto HALO_X_TOKEN_BUFFER_LIB="$PWD/competition/genesis/x-opt/native.so"; exec python scripts/benchmarks/reference/compare.py measure muse-glimmer-30b-tokenization-cpu16 --root "$(mktemp -d)"'
```

- Initial muse-spark-open-data-processing-cpu16 · 1,325.2 → 3,020.2 rows/s (+127.90%).
- Confirmation muse-spark-open-data-processing-cpu16 · 1,291.8 → 3,611.2 rows/s (+179.55%).

Same-host paired ratios against the incumbent in reverse orders were 1.440× and 1.589×.

```bash
sh -c 'set -eu; unset HALO_X_BFD_BITSET; export HALO_X5_LOCAL_MAP_PAYLOAD=0 HALO_X_TOKEN_BUFFER=auto HALO_X_TOKEN_BUFFER_LIB="$PWD/competition/genesis/x-opt/native.so"; exec python scripts/benchmarks/reference/compare.py measure muse-spark-open-data-processing-cpu16 --root "$(mktemp -d)"'
```

## Source and correctness

Measured revision 13816fb7161cd906c768b17406ccb18b58e76218, tree cacc7ee43cb3e48c6690fbc07685845971536316. Use Halo 1.3.0 on x86-64 with 16 pinned workers. The command runs on base b33183caa566f75af85d7d9d71b53f28ac91bd47 and head. The kit and row files are unchanged. The library loads inside preparation. Its independent rebuild and selected binary both hash to 2453fe119d312dd7242e32d276ef9bb58a9f9ea5e0cfff16425e4e2a0a6fcaa1. Source, notices, lockfile and BUILD.sh are in competition/genesis/x-opt/build.

The direct path requires isolated, non-inverted Split followed by ByteLevel without prefix insertion or a second regex. Other configurations use the original path. Glimmer omits BOS only under the original add_special_tokens=False contract. We compared 12,112 token sequences and checked ordered official digests. Neither IPC byte parity nor GPU acceleration is claimed here.

One shared implementation for opt-meta and opt-mistral. Primary numbers are the initial complete report. Raw receipts retain full precision. Existing trajectories cover earlier work. The supplement contains eight scoped original coding calls and omits unrelated activity and private outputs.

## Platforms used

HF Jobs ran the selected CPU16 row and its independent repeat. Modal ran the earlier CPU16 incumbent comparison (three measured repeats per side) used to guide this replacement. No Modal performance attribution for the new row. Hugging Face supplies the reference dataset and tokenizer assets. The kit runs three measured cold launches per side plus one warmup per side. Tokenizers 0.23.1 supplies the regex, byte mapping and BPE implementation. Codex assisted implementation and verification.