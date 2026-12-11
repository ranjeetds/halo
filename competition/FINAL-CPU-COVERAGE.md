opt-gpt-oss | gpt-oss-20b-tokenization-cpu16

Guarded fusion of text tokenization and row acceptance shares the production patch with Gemma and Meta. The stock fallback and cache settings remain.

Declared reference gain +35.53%. Stock 2714332.6 and optimized 3678672.1 text-tokens/s.

gpt-oss-20b-data-processing-cpu16 | Independently confirmed
initial · +44.12% · noise 6.73% · whole launch 59.0 → 49.0 s
confirmation · +52.43% · noise 12.43% · whole launch 59.7 → 46.6 s

The ordered logical outputs matched on qualifying comparisons. This establishes equality at the logical-output level. The official kit and production selection stay frozen. Reference phase gains are reported separately. The measurements provide no end-to-end training result.

Reproduce the declared row with python scripts/benchmarks/reference/compare.py measure gpt-oss-20b-tokenization-cpu16 --root "$(mktemp -d)". Use the stock result and reproduction materials in competition/.

Official base b33183caa566f75af85d7d9d71b53f28ac91bd47. Frozen production e570272c9a5777bbed7a9e95a35044bab8dcbc84.
