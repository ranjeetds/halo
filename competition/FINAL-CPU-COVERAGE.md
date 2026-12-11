opt-gemma | gemma4-26b-a4b-data-processing-cpu16

Guarded fusion of text tokenization and row acceptance shares the production patch with GPT-OSS and Meta. The stock fallback and cache settings remain.

Declared reference gain +29.89%. Stock 2075.7 and optimized 2696.1 rows/s.

gemma4-26b-a4b-tokenization-cpu16 | Independently confirmed
initial · runtime failure or missing archive
initial · +27.02% · noise 3.77% · whole launch 43.1 → 37.4 s
confirmation · +31.63% · noise 3.60% · whole launch 55.0 → 48.1 s

The ordered logical outputs matched on qualifying comparisons. This establishes equality at the logical-output level. The official kit and production selection stay frozen. Reference phase gains are reported separately. The measurements provide no end-to-end training result.

Reproduce the declared row with python scripts/benchmarks/reference/compare.py measure gemma4-26b-a4b-data-processing-cpu16 --root "$(mktemp -d)". Use the stock result and reproduction materials in competition/.

Official base b33183caa566f75af85d7d9d71b53f28ac91bd47. Frozen production 0f7ba27d9a99835c15f77f5ce6ee46fcd975e339.
