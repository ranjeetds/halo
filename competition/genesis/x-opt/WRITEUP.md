# GENESIS opt-hf CPU16 research review

Team lead @ranjeetds. Codex assisted implementation and verification.

The native tokenizer runs behind an exact wrapper eligibility guard, loads the pinned Linux x86-64 library inside measured preparation and uses stock packing. Complete source, lockfile and notices are under build/.

The benchmark executed the exact source `367d421966dd37a0fb294e47bf9abc7b8ce6128e` against official Halo base `b33183caa566f75af85d7d9d71b53f28ac91bd47`. Each comparison used one discarded warm-up and three measured launches per arm, on 16 pinned CPUs. Every checked result below uses the unchanged benchmark kit.

- `qwen3-4b-data-processing-cpu16` measured 1,346.1 to 2,457.8. Official gain +82.59%. Median whole launch 104.1 to 71.1 s.
- `qwen3-4b-tokenization-cpu16` measured 1,084,830.6 to 2,057,883.7. Official gain +89.70%. Median whole launch 127.3 to 80.8 s.

Use the exact Halo 1.3.0 Blackwell image, pinned `Qwen/Qwen3-4B-Instruct-2507` revision `cdbee75f17c01a7cc42f958dc650907174af0554` and official FineWeb-Edu sample. Run the manifest command for one launch or compare.py run with the selected row and official base for the paired repeat set.

## Platforms used

Hugging Face Jobs hosted the native CPU16 screening and paired research workloads. White Circle supplied Halo and the reference kit. Retain the original model and dataset attribution. The exact public writeup and trajectory clearance are separate release gates.

## Frozen-relative confirmation

A separate native CPU16 allocation compared the exact selected candidate with frozen GENESIS on the original Qwen tokenization row. Median throughput rose from 1,406,881.2 to 2,795,258.3 text-tokens/s (+98.68%) and median whole launch moved from 108.9 s to 70.0 s. The unchanged official kit passed every check. Local mask and cache fixtures establish exact masks and IDs, repeat-key stability, and cache invalidation under truncation, EOS and binary changes.
