"""Reproduce paired exact-artifact CSV evaluation with deterministic batch order."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
from random import Random
from time import monotonic

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from csv_bank import bank, parse, with_evidence

MODEL = "google/gemma-4-E2B-it"
PIN = "4adf15748de9e1a0097b6274cee9c15836c41c37"
SHA256 = "e76a2b8585065d9ddae166f82c254a1fb7bb7b9b14bd9976cfc0746f55797e94"
SEEDS = (13877, 209179, 592389)
PANEL_SHA256 = "2aff3e3f55bafbbee857162627cef7189fc1578992c4e6233cb2f6ffee0d2037"


def evaluate(adapter, emit, seeds=SEEDS, arms=("base", "adapter")):
    import torch
    from peft import PeftModel
    from transformers import AutoModelForImageTextToText, AutoTokenizer, set_seed

    panel = bank("confirmation")
    panel_digest = hashlib.sha256(json.dumps(panel).encode()).hexdigest()
    if len(panel) != 96 or panel_digest != PANEL_SHA256:
        raise ValueError("Confirmation cases differ from the registered panel")
    set_seed(seeds[0])
    start = monotonic()
    digest = None
    if "adapter" in arms:
        digest = hashlib.sha256((adapter / "adapter_model.safetensors").read_bytes()).hexdigest()
        if digest != SHA256:
            raise ValueError(f"Unexpected release adapter hash {digest}")
    tokenizer = AutoTokenizer.from_pretrained(MODEL, revision=PIN, padding_side="left")
    model = AutoModelForImageTextToText.from_pretrained(
        MODEL, revision=PIN, dtype=torch.bfloat16, device_map={"": 0}, attn_implementation="eager"
    ).eval()
    emit(dict(adapter_sha256=digest, pin=PIN, panel_sha256=panel_digest,
              load_seconds=monotonic()-start, evaluation_seeds=list(seeds), greedy=True))
    for arm in arms:
        if arm == "adapter":
            model = PeftModel.from_pretrained(model, adapter).eval()
        for seed in seeds:
            set_seed(seed)
            order = list(range(len(panel)))
            Random(seed).shuffle(order)
            for offset in range(0, len(order), 16):
                indices = order[offset:offset+16]
                texts = [
                    tokenizer.apply_chat_template(
                        [{"role": "user", "content": with_evidence(panel[i])}],
                        enable_thinking=False, tokenize=False, add_generation_prompt=True
                    )
                    for i in indices
                ]
                batch = tokenizer(texts, padding=True, add_special_tokens=False, return_tensors="pt").to("cuda")
                torch.cuda.synchronize()
                tick = monotonic()
                with torch.inference_mode():
                    output = model.generate(**batch, do_sample=False, max_new_tokens=48)
                torch.cuda.synchronize()
                elapsed = monotonic()-tick
                decoded = tokenizer.batch_decode(output[:, batch.input_ids.shape[1]:], skip_special_tokens=True)
                rows = []
                for i, text in zip(indices, decoded, strict=True):
                    result = parse(text)
                    rows.append(dict(id=i, output=text, valid=result is not None, correct=result == panel[i]["answer"]))
                emit(dict(arm=arm, seed=seed, rows=rows, seconds=elapsed,
                          prompt_positions=int(batch.attention_mask.sum())))
    emit(dict(complete=True, seconds=monotonic()-start, peak_bytes=torch.cuda.max_memory_allocated()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--adapter", type=Path)
    parser.add_argument("--arm", choices=("base", "adapter", "both"), default="both")
    parser.add_argument("--seed", type=int, choices=SEEDS,
                        help="Run one registered evaluation order in this process")
    args = parser.parse_args()
    seeds = SEEDS if args.seed is None else (args.seed,)
    arms = ("base", "adapter") if args.arm == "both" else (args.arm,)
    if "adapter" in arms and args.adapter is None:
        parser.error("--adapter is required for adapter evaluation")
    evaluate(args.adapter, lambda obj: print(json.dumps(obj), flush=True), seeds, arms)
