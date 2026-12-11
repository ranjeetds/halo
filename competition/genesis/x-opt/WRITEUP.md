# GENESIS opt-gpt-oss CPU16 research review

Team lead @ranjeetds. Codex assisted implementation and verification.

The native tokenizer runs behind an exact wrapper eligibility guard, loads the pinned Linux x86-64 library inside measured preparation and uses stock packing. Complete source, lockfile and notices are under build/.

The benchmark executed the exact source `31a83cdeab74b8d068289bbc1167e2116410054b` against official Halo base `b33183caa566f75af85d7d9d71b53f28ac91bd47`. Each comparison used one discarded warm-up and three measured launches per arm, on 16 pinned CPUs. Every checked result below uses the unchanged benchmark kit.

- `gpt-oss-20b-data-processing-cpu16` measured 1,376.0 to 2,740.6. Official gain +99.17%. Median whole launch 104.5 to 65.8 s.
- `gpt-oss-20b-tokenization-cpu16` measured 1,401,675.3 to 2,751,523.1. Official gain +96.30%. Median whole launch 106.0 to 67.0 s.

Use the exact Halo 1.3.0 Blackwell image, pinned `openai/gpt-oss-20b` revision `6cee5e81ee83917806bbde320786a8fb61efebee` and official FineWeb-Edu sample. Run the manifest command for one launch or compare.py run with the selected row and official base for the paired repeat set.

## Platforms used

Hugging Face Jobs hosted the native CPU16 screening and paired research workloads. White Circle supplied Halo and the reference kit. Retain the original model and dataset attribution. The exact public writeup and trajectory clearance are separate release gates.
