"""Validate the six isolated evaluation receipts without importing model libraries."""
import argparse
import hashlib
import json
from pathlib import Path

from evaluate import PANEL_SHA256, PIN, SEEDS, SHA256


def read_events(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def summarize(root):
    worker = read_events(root / "receipt.jsonl")
    if worker[-1]["state"] != "complete":
        raise ValueError("Missing worker completion")
    results = {}
    for arm in ("base", "adapter"):
        reference = None
        for seed in SEEDS:
            path = root / f"{arm}-{seed}.jsonl"
            metadata, *batches, terminal = read_events(path)
            if (metadata["panel_sha256"] != PANEL_SHA256 or metadata["pin"] != PIN
                    or metadata["adapter_sha256"] != (SHA256 if arm == "adapter" else None)
                    or metadata["evaluation_seeds"] != [seed] or metadata["greedy"] is not True
                    or terminal.get("complete") is not True
                    or any(event["arm"] != arm or event["seed"] != seed for event in batches)):
                raise ValueError(f"Wrong artifact or invocation receipt: {path.name}")
            rows = sorted((row for batch in batches for row in batch["rows"]), key=lambda row: row["id"])
            if [row["id"] for row in rows] != list(range(96)):
                raise ValueError(f"Missing or duplicate case IDs: {path.name}")
            if reference is None:
                reference = rows
            results[f"{arm}-{seed}"] = {
                "n": len(rows),
                "valid": sum(row["valid"] for row in rows),
                "correct": sum(row["correct"] for row in rows),
                "changes_from_first": {
                    field: sum(left[field] != right[field] for left, right in zip(reference, rows, strict=True))
                    for field in ("output", "valid", "correct")
                },
                "model_load_seconds": metadata["load_seconds"],
                "generation_seconds": sum(batch["seconds"] for batch in batches),
                "evaluator_seconds": terminal["seconds"],
                "peak_allocated_bytes": terminal["peak_bytes"],
                "raw_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            }
    staging = next(item["elapsed"] for item in worker if item["state"] == "staging")
    staged = next(item["elapsed"] for item in worker if item["state"] == "staged")
    return {"run_id": worker[-1]["run_id"], "worker_seconds": worker[-1]["elapsed"],
            "staging_seconds": staged - staging, "results": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipts", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(args.receipts), indent=2))
