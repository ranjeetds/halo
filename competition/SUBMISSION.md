# GENESIS · opt-inkling

Team lead and solo participant @ranjeetds. The participant acknowledgment is recorded on the registered private competition branch.

Fuse text tokenization and row acceptance in one typed Arrow map. Preserve the tokenizer wrapper and stock packing semantics. The selected official row `inkling2-small-tokenization-cpu16` on base `b33183caa566f75af85d7d9d71b53f28ac91bd47` measured 3,400,188.6 to 4,673,494.9 text-tokens/s. Median whole launch was 56.3 to 48.6 s. The separate frozen-relative evidence uses the same production files and its own host.

## Reproduction

```sh
sh -c 'unset HALO_X_TOKEN_BUFFER HALO_X_TOKEN_BUFFER_LIB HALO_X_BFD_BITSET; exec python scripts/benchmarks/reference/compare.py measure inkling2-small-tokenization-cpu16 --root "$(mktemp -d)"'
```

Modal hosted native CPU16 measurements. White Circle supplies the unchanged official reference kit. The tested path keeps both optional experimental features disabled. The native 100,000-row packed replay matched all token IDs, pack boundaries and saved Arrow bytes across stock, frozen and the successor.
