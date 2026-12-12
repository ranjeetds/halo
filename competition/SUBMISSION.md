# GENESIS · opt-meta

Public submission branch `ranjeetds/halo:opt-meta`. Team lead and solo participant: @ranjeetds. The acknowledgment is recorded on the registered private branch.

The guarded native packed-preparation path targets Muse Spark Open (`unsloth/Muse-Spark-Open-816B-A42B` at `49cade7b0c6ed297f0434229ac67eea5f9ae1220`). On the unchanged official CPU16 kit, Spark throughput increased from 2,630.82 to 5,330.77 rows/s (+102.63%) and median whole launch fell from 60.8 to 39.0 seconds. The official checks and packed IPC parity passed across five cold measurements per side and discarded warmups.

The same exact measured revision `eaed9b9a2e274bc8848b4e10091d86f802d21d65` also passed the Glimmer tokenization CPU16 row at 4,633,288.18 to 6,187,653.22 text-tokens/s (+33.55%) with its row-specific settings, over three measured repeats per side and discarded warmups. Organizer-measured phase shares are unavailable.

Run Spark with:
```sh
sh -c 'set -eu; unset HALO_X_BFD_BITSET HALO_X_TOKEN_BUFFER HALO_X_TOKEN_BUFFER_LIB; export HALO_X5_LOCAL_MAP_PAYLOAD=1 HALO_X_TOKEN_BUFFER=ids HALO_X_TOKEN_BUFFER_LIB="$PWD/competition/genesis/x-opt/native.so"; exec python scripts/benchmarks/reference/compare.py measure muse-spark-open-data-processing-cpu16 --root "$(mktemp -d)"'
```

Run Glimmer with:
```sh
sh -c 'set -eu; unset HALO_X_BFD_BITSET HALO_X_TOKEN_BUFFER HALO_X_TOKEN_BUFFER_LIB; export HALO_X5_LOCAL_MAP_PAYLOAD=0; exec python scripts/benchmarks/reference/compare.py measure muse-glimmer-30b-tokenization-cpu16 --root "$(mktemp -d)"'
```

Modal supplied the timed CPU16 runs. White Circle supplies Halo and the kit, Hugging Face publishes FineWeb-Edu, and Meta supplies the pinned model tokenizers. Native code and dependencies are attributed under `competition/genesis/x-opt/build`. Codex assisted the work.
