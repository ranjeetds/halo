# GENESIS · opt-meta

Public submission branch `ranjeetds/halo:opt-meta`. Team lead: @ranjeetds. The participant acknowledgment is recorded in the private repository.

Capability-based routing preserves template-sensitive tokenization. Spark's ID-preserving ByteLevel backend uses the guarded native IDs path and file-backed worker callback. Glimmer's BOS-inserting template keeps the stock tokenizer path within the same source tree.

- **Primary Spark CPU16** · 3,066.36 to 5,899.71 rows/s (**+92.40%**) against the official base. Median whole launch 50.0 to 32.9 seconds. Model `unsloth/Muse-Spark-Open-816B-A42B` at `49cade7b0c6ed297f0434229ac67eea5f9ae1220`.
- **Complementary Glimmer CPU16** · 3,882,783.43 to 5,279,936.84 text-tokens/s (**+35.98%**) against the official base. Model `meta-models/Muse-Glimmer-30B` at `1297fd7dfeac4598948a5d15886968435c81c2b7`.
- Both rows used the unchanged official kit, three repeats per side and one discarded warmup per side. The run verified exact Spark packed Arrow bytes and Glimmer ordered tokenization.
- Spark was **+9.86%** over one incumbent launch on the same qualification host. The earlier two paired native screens measured **+8.24%** and **+14.77%** versus the incumbent. The historical **+102.63%** belongs to measured revision `eaed9b9a2e274bc8848b4e10091d86f802d21d65` on a separate host. Organizer-measured phase shares are unavailable.

Measured revision `03cc6c3df66b3a444493734c8e54dde904c60b1f` and tree `62ea59c6442b83f194f81687702f702237756f33`. [Primary receipt](genesis/final-meta/spark/result.json), [complementary receipt](genesis/final-meta/glimmer/result.json), and [source identity](genesis/final-meta/source-identity.json).

## Reproduce

Run from the submission checkout in Halo's pinned 1.3.0 environment on an x86-64 CPU16 host.

```sh
sh -c 'set -eu; unset HALO_X_BFD_BITSET; export HALO_X5_LOCAL_MAP_PAYLOAD=0 HALO_X_TOKEN_BUFFER=auto HALO_X_TOKEN_BUFFER_LIB="$PWD/competition/genesis/x-opt/native.so"; exec python scripts/benchmarks/reference/compare.py run muse-spark-open-data-processing-cpu16 --base b33183caa566f75af85d7d9d71b53f28ac91bd47 --repeats 3 --root "$(mktemp -d)"'
sh -c 'set -eu; unset HALO_X_BFD_BITSET; export HALO_X5_LOCAL_MAP_PAYLOAD=0 HALO_X_TOKEN_BUFFER=auto HALO_X_TOKEN_BUFFER_LIB="$PWD/competition/genesis/x-opt/native.so"; exec python scripts/benchmarks/reference/compare.py run muse-glimmer-30b-tokenization-cpu16 --base b33183caa566f75af85d7d9d71b53f28ac91bd47 --repeats 3 --root "$(mktemp -d)"'
```

## Platforms used

Modal supplied one 16-core host for the two official rows, including 12 measured launches and four discarded warmups, plus two incumbent controls. White Circle supplies Halo and the kit. Hugging Face hosts FineWeb-Edu and the pinned model tokenizers. The native source, dependency lock, offline build and notices are in `competition/genesis/x-opt/build`. Codex assisted the work.
