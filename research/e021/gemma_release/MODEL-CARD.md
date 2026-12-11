---
base_model: google/gemma-4-E2B-it
license: apache-2.0
library_name: peft
tags: [halo, white-circle-halo-competition, csv]
---

# GENESIS DictReader adapter

Private participant review draft for the White Circle Halo Competition, track `ft-gemma`. Team lead @ranjeetds.

The proposed artifact is the first qualifying training seed, selected by chronology. The later independently trained adapter remains replication evidence. Both checkpoints use rank-8 LoRA over query and value projections. The proposed adapter uses base revision `4adf15748de9e1a0097b6274cee9c15836c41c37`, BF16 and seed 13877.

The task extracts a named column as one ordered list, preserving explicit empty values and applying a caller-specified rest value to missing fields. On the first 96-case fresh in-contract panel, paired greedy decoding yielded 46/96 versus 74/96 exact. The fresh replication using the second training seed yielded 29/96 versus 65/96 on its own panel. These panels share row structures with training. OpenBookQA and GSM8K retention uses forced-choice labels under identical base/adapter interfaces. On the common public panels the first adapter scores 238/320 versus base 236/320 on OpenBookQA, and 118/320 versus base 120/320 on GSM8K. One-sided 95% lower differences are −1.25 and −3.75 percentage points, both above the registered −5-point margin.

On six broader CSV structures, both base and adapter scored 0/96 exact. The adapter increased parser-accepted responses from 32 to 93. Use a deterministic reader for production-grade CSV parsing. Model output can confuse physical lines with records, mishandle delimiters and embedded quotes, or conflate missing with empty. This study does not establish broad technical or free-form retention.

The base model is distributed under Apache 2.0. Include upstream license and attribution with any authorized export. The private review archive contains the adapter and config only when explicitly designated as a restricted local artifact bundle.
