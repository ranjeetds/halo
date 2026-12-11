"""Export the exact ordered first-seed message dataset."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from csv_bank import bank, with_evidence

def training_rows():
    return [
        {"messages": [
            {"role": "user", "content": with_evidence(row) if i % 2 else row["question"]},
            {"role": "assistant", "content": json.dumps(row["answer"], separators=(",", ":"))},
        ]}
        for i, row in enumerate(bank("train"))
    ]

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--halo-dataset", type=Path)
    args = parser.parse_args()
    rows = training_rows()
    content = "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows)
    args.output.write_text(content, encoding="utf-8")
    print(hashlib.sha256(content.encode()).hexdigest())
    if args.halo_dataset:
        from datasets import Dataset, DatasetDict

        DatasetDict({"train": Dataset.from_list(rows)}).save_to_disk(str(args.halo_dataset))
