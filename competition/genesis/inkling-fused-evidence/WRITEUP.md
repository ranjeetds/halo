# Inkling raw-text tokenization

Team lead @ranjeetds.

The fused path runs exact per-row tokenization and acceptance in one typed Arrow map. It eliminates the separate rejection pass but keeps the certified wrapper, EOS policy, retained row semantics and stock BFD. The native ELF and bitset are disabled for both results. Modal hosted two CPU16 placements using Halo 1.3.0. FineWeb-Edu and the original Inkling tokenizer snapshots were pinned by the official row.

US East official stock results were 3,400,188.65 to 4,673,494.94 text-tokens/s (+37.45%); whole launch 56.3 to 48.6 s. US West frozen-relative results were 3,162,148.12 to 3,606,400.01 text-tokens/s (+14.05%); whole launch 65.2 to 61.9 s. Do not pool or cross-divide host baselines. Both unchanged official tokenization pairs passed. Both cite measured production source `8bec3cc078b97f601f45045c013eb162f1611cfe`; the release is based on the selected Inkling branch and has identical production, template and benchmark trees.

Each host matched ordered tokens and batch digests over 100,000 rows. Independent 512-row local mask and cache-key checks passed and local packed IPC matched. The first packed follow-up stopped before launch because the paired driver rejected a one-repeat request. A separate native CPU16 correctness replay used one official measure launch from each source. The three packed outputs matched exactly over 23,469 packed rows and 95,781,865 tokens, including stock BFD boundaries, all block digests and raw Arrow SHA-256 51c30f63885b313cb4ba32d522d548d61f89d13112648994557df08aa4b7e068. This replay yields parity evidence only. The proposed manifest uses only the original official East result block. The West samples retain per-launch process-tree RSS and PSS, which can differ due to shared pages.
