opt-nemotron | nemotron-3.5-lightning-tokenization-cpu16

Guarded Arrow rejection filtering preserves row order and the stock fallback for unsupported paths.

Declared reference gain +19.47%. Stock 3943047.6 and optimized 4710778.0 text-tokens/s.

nemotron-3.5-lightning-data-processing-cpu16 | Measured without qualifying replication
initial · +23.72% · noise 16.52% · whole launch 58.9 → 50.7 s
confirmation · +0.00% · noise 15.89% · whole launch 55.7 → 54.6 s

The ordered logical outputs matched on qualifying comparisons. This establishes equality at the logical-output level. The official kit and production selection stay frozen. Reference phase gains are reported separately. The measurements provide no end-to-end training result.

Reproduce the declared row with python scripts/benchmarks/reference/compare.py measure nemotron-3.5-lightning-tokenization-cpu16 --root "$(mktemp -d)". Use the stock result and reproduction materials in competition/.

Official base b33183caa566f75af85d7d9d71b53f28ac91bd47. Frozen production 0cb0872f49701455f8cfa2604215087dea66bd78.
