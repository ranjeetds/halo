# GENESIS · opt-inkling

Model: `thinkingmachines/Inkling-2-Small` · Measured revision: `8bec3cc078b97f601f45045c013eb162f1611cfe` · Category: `tokenization`

Team lead: @ranjeetds. Solo submission on public branch `opt-inkling`.

Fuse text tokenization and row acceptance in one typed Arrow map. Preserve the tokenizer wrapper and stock packing semantics. The selected official row `inkling2-small-tokenization-cpu16` on base `b33183caa566f75af85d7d9d71b53f28ac91bd47` measured 3,400,188.6 to 4,673,494.9 text-tokens/s. The kit measured three launches per side after warm-up. Median whole launch was 56.3 to 48.6 s. The separate comparison against the earlier implementation used the same production files on its own host.

## Reproduction

```sh
sh -c 'unset HALO_X_TOKEN_BUFFER HALO_X_TOKEN_BUFFER_LIB HALO_X_BFD_BITSET; exec python scripts/benchmarks/reference/compare.py measure inkling2-small-tokenization-cpu16 --root "$(mktemp -d)"'
```

Modal hosted native CPU16 measurements. White Circle supplies the unchanged official reference kit. The tested path keeps both optional experimental features disabled. The packed replay matched token IDs, pack boundaries and saved Arrow bytes. The result covers CPU tokenization only.

## Acknowledgment

- Rules read and accepted by: @ranjeetds, 2026-12-05
