# GENESIS DictReader contract learning

Branch `ft-gemma` in the participant's public fork. Team lead and sole participant: @ranjeetds.

Native Halo SFT on 320 verified training messages improved exact in-contract extraction from 46/96 to 74/96, or 29.17 percentage points. All three separately invoked evaluation seeds reproduced this result. Both arms scored 0/96 on broader CSV structures. See the evaluation locator, reproducibility instructions and writeup in the manifest.

The pinned Google Gemma base uses Apache 2.0. Python documentation supplied the CSV specification. Modal hosted training and evaluation; Firecrawl supplied source lineage for half of the training prompts. Coding agent: Codex (gpt-6.2-sol).

Model: `google/gemma-4-E2B-it`. Training seed: `13877`.

## Cold training reproduction

Run from the repository root in the official Halo 1.3.0 Blackwell image.

```bash
python research/e021/gemma_release/export_dataset.py /tmp/genesis-gemma-train.jsonl --halo-dataset /tmp/e021-pointer/data && PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}" python scripts/training/sft.py research/e021/gemma_release/sft.yaml
```

For evaluation, set `ADAPTER` to the downloaded [adapter](https://huggingface.co/Ranjeet/genesis-gemma-e021-adapter) directory and `OUTPUT_DIR` to a new directory path. Run `bash research/e021/gemma_release/final-eval.sh`. The [training file](https://huggingface.co/datasets/Ranjeet/genesis-gemma-e021-data/blob/main/train.jsonl) excludes the [confirmation panel](https://huggingface.co/datasets/Ranjeet/genesis-gemma-e021-data/blob/main/evaluation/confirmation.json). See the [seed results](../research/e021/gemma_release/final-seed-summary.json).

The cold run on one B200 reproduced the selected adapter digest. The original qualified adapter remains the submitted model.

## Platforms used

Lovable implements the six-workflow GENESIS Performance Laboratory, including the selected Gemma evidence review and reproducibility demonstrations. [Demonstration](https://pixel-perfect-replay-23075.lovable.app).

## Acknowledgment

- Rules read and accepted by: @ranjeetds, 2026-12-05
