opt-mistral | mistral-small-4-data-processing-cpu16

Guarded fast-tokenizer batching and guarded Arrow rejection filtering share the implementations used across the Qwen, Inkling and Nemotron evidence.

Declared reference gain +29.59%. Stock 4236.9 and optimized 5490.6 rows/s.

mistral-small-4-tokenization-cpu16 | Independently confirmed
initial · +29.51% · noise 24.57% · whole launch 58.7 → 49.7 s
confirmation · runtime failure or missing archive
approved follow-up confirmation · runtime failure, no verdict
confirmation · +31.12% · noise 10.26% · whole launch 39.9 → 34.9 s

The ordered logical outputs matched on qualifying comparisons. This establishes equality at the logical-output level. The official kit and production selection stay frozen. Reference phase gains are reported separately. The measurements provide no end-to-end training result.

Reproduce the declared row with python scripts/benchmarks/reference/compare.py measure mistral-small-4-data-processing-cpu16 --root "$(mktemp -d)". Use the stock result and reproduction materials in competition/.

Official base b33183caa566f75af85d7d9d71b53f28ac91bd47. Frozen production 65c98b44f0ebf6c0bf080593df2c49dc975e9a0f.
