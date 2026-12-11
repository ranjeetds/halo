opt-hf | qwen3-4b-tokenization-cpu16

Guarded fast-tokenizer batching pins the cache identity and preserves wrapper, slow/custom tokenizer and special-token behavior.

Declared reference gain +13.83%. Stock 3161640.1 and optimized 3598997.0 text-tokens/s.

qwen3-4b-data-processing-cpu16 | Measured without qualifying replication
earlier base-first allocation · runtime timeout, no verdict
earlier candidate-first allocation · +7.65% · noise 5.97% · whole launch 65.7 → 60.7 s
confirmation · +0.00% · noise 38.05% · whole launch 62.5 → 64.7 s

The ordered logical outputs matched on qualifying comparisons. This establishes equality at the logical-output level. The official kit and production selection stay frozen. Reference phase gains are reported separately. The measurements provide no end-to-end training result.

Reproduce the declared row with python scripts/benchmarks/reference/compare.py measure qwen3-4b-tokenization-cpu16 --root "$(mktemp -d)". Use the stock result and reproduction materials in competition/.

Official base b33183caa566f75af85d7d9d71b53f28ac91bd47. Frozen production cc1d279c189aa3c303fbc07420a7448a96a9adcf.
