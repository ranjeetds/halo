# GENESIS contract learning with Halo

Team lead @ranjeetds. Private writeup for participant review.

We trained the official native Halo SFT path in the Halo 1.3.0 Blackwell image with the exact dataset and YAML in this package. Run the reproduction commands below inside that image on one B200. The original measured recipe took 72.19 seconds in the native training subprocess and 210.45 seconds in the end-to-end pilot controller. SFT and later inference jobs are charged separately. The validated clean checkout is an inference provenance check. Original training executed the image's packaged Halo checkout.

```bash
python research/e021/gemma_release/export_dataset.py /tmp/genesis-e021-train.jsonl --halo-dataset /tmp/e021-pointer/data
python /workspace/scripts/training/sft.py research/e021/gemma_release/sft.yaml
python research/e021/gemma_release/evaluate.py --adapter /path/to/exact-adapter
```

Published claims should distinguish new instances of the original contract from templates and dialects. The selected adapter improved 46/96 to 74/96 on the first fresh panel, +29.17 pp with paired 95% interval +16.67 to +41.67 pp. The second seed improved 29/96 to 65/96 on a distinct generated bank, +37.50 pp with interval +26.04 to +48.96 pp. Both meet registered constrained OpenBookQA and GSM8K retention. The broader bank returned 0/96 exact on both arms. This bounds the claim to the original contract and generated structure.

## Platforms used

Modal ran native SFT, persisted the two adapters privately and ran independent inference and retention. The prior E021 Gemma-associated gross cost was approximately $3.10, including screening and confirmation. This is gross metering before sponsor credits and allowances.

Firecrawl extracted the canonical English Python DictReader evidence after Linkup Pause discovery yielded a localized result that failed the language check. The E021 source audit charged two Firecrawl extraction units and five Linkup Training units across the CSV and JSON Pointer investigations. Verified CSV semantics informed the 160 evidence-containing training prompts. The direct ordinary control is the standard library verifier, which also gives exact answers on the stress bank. Earlier same-item inference with versus without the paraphrased clause produced 37/64 versus 38/64 base, and 54/64 versus 43/64 trained. Training mixed both prompt styles. These comparisons measure inference context under the mixed recipe. They cannot isolate the effect of provider use or evidence during training. Native scoring is independently executable.

Relevant upstream materials are the pinned Gemma base, official Halo and Python standard-library documentation. See the model card, dataset card and source receipt. Use the submitted official links after participant approval.

## Exact artifact confirmation

A separate B200 loaded the first persisted adapter and reproduced 46/96 → 74/96 exact at three seeded batch orders. Each order uses the same items and greedy decoding. The replay took 98.67 seconds with peak device allocation of 10.49 GB. Synchronized base generation totaled 31.24 seconds and the subsequently loaded adapter totaled 17.45 seconds. Base ran first, so these totals include warm-up effects and do not establish an inference speedup. The broad Gemma comparison used a clean competition checkout for provenance verification and the pinned Transformers inference path. It reproduced the exact adapter hash. Two failed replay launches are charged and retained. The first exposed a missing import before inference, and the second exposed a mistyped expected hash. The corrected replay verified the downloaded bytes successfully against the historical receipt.

Ministral 3 3B obtained 0/96 exact on the broader structures and 8/64 exact on the original contract development panel. Both preregistered gates failed. No Ministral adapter was trained. The broader Gemma run obtained 32/96 parser-accepted base outputs versus 93/96 adapted, with zero exact either side.
