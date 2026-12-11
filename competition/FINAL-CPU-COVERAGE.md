opt-meta | muse-glimmer-30b-tokenization-cpu16

Guarded fusion of text tokenization and row acceptance shares the production patch with Gemma and GPT-OSS. The stock fallback and cache settings remain.

Declared reference gain +50.43%. Stock 2936458.4 and optimized 4417384.2 text-tokens/s.

muse-glimmer-30b-data-processing-cpu16 | Independently confirmed
initial · +36.84% · noise 12.27% · whole launch 61.4 → 54.1 s
confirmation · +39.47% · noise 3.10% · whole launch 61.8 → 52.4 s

muse-spark-open-tokenization-cpu16 | Independently confirmed
initial · +39.86% · noise 36.95% · whole launch 59.4 → 49.8 s
confirmation · provider preemption, no verdict
approved follow-up confirmation · +36.48% · noise 17.45% · whole launch 43.9 → 38.1 s

muse-spark-open-data-processing-cpu16 | Independently confirmed
initial · +44.72% · noise 8.95% · whole launch 48.9 → 39.7 s
confirmation · +41.59% · noise 6.68% · whole launch 47.6 → 39.2 s

The ordered logical outputs matched on qualifying comparisons. This establishes equality at the logical-output level. The official kit and production selection stay frozen. Reference phase gains are reported separately. The measurements provide no end-to-end training result.

Reproduce the declared row with python scripts/benchmarks/reference/compare.py measure muse-glimmer-30b-tokenization-cpu16 --root "$(mktemp -d)". Use the stock result and reproduction materials in competition/.

Official base b33183caa566f75af85d7d9d71b53f28ac91bd47. Frozen production 9c4554f03f3f7cc0ba131a3e8d5e68ad2825e16d.
