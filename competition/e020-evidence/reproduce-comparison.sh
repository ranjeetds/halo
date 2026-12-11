#!/usr/bin/env bash
# Run a full official CPU16 comparison on an unmodified benchmark kit.
set -euo pipefail
patch_file=$(realpath "${1:?candidate patch}")
out=$(realpath "${2:?output directory}")
row=${3:?official tokenization row}
comparison_patch=${4:-}
if [[ -n "$comparison_patch" ]]; then comparison_patch=$(realpath "$comparison_patch"); fi
case "$row" in
  qwen3-4b-tokenization-cpu16|gpt-oss-20b-tokenization-cpu16|gemma4-26b-a4b-tokenization-cpu16|gemma4-26b-a4b-data-processing-cpu16|mistral-small-4-tokenization-cpu16|mistral-small-4-data-processing-cpu16|nemotron-3.5-lightning-tokenization-cpu16|nemotron-3.5-lightning-data-processing-cpu16|inkling2-small-tokenization-cpu16|inkling2-small-data-processing-cpu16|muse-glimmer-30b-tokenization-cpu16|muse-glimmer-30b-data-processing-cpu16|muse-spark-open-tokenization-cpu16|muse-spark-open-data-processing-cpu16) ;;
  *) exit 2 ;;
esac
base=b33183caa566f75af85d7d9d71b53f28ac91bd47
scratch=$(mktemp -d /tmp/e009-reference.XXXXXX)
lscpu > "$out/cpu.txt"
awk '/Cpus_allowed_list|Mems_allowed_list/' /proc/self/status >> "$out/cpu.txt"
if command -v nvidia-smi >/dev/null && nvidia-smi -L >/dev/null 2>&1; then
  nvidia-smi --query-gpu=name,memory.total --format=csv,noheader > "$out/accelerator.txt"
fi
git clone --quiet --depth 100 --single-branch --branch competition https://github.com/whitecircle/halo.git "$scratch/source"
cd "$scratch/source"
git switch --quiet --detach "$base"
if [[ -n "$comparison_patch" ]]; then
  # A participant-code comparator is used only for the same-host ablation.
  git apply "$comparison_patch"
  git -c user.name=GENESIS -c user.email=genesis@invalid.example commit --quiet -am 'Prepare measured fallback for ablation'
  comparison_base=$(git rev-parse HEAD)
  git switch --quiet --detach "$base"
else
  comparison_base=$base
fi
git apply --check "$patch_file"
git apply "$patch_file"
git -c user.name=GENESIS -c user.email=genesis@invalid.example commit --quiet -am 'Replay candidate tokenizer implementation'
git diff --quiet "$base" -- scripts/benchmarks/reference/
git rev-parse HEAD > "$out/candidate-commit.txt"
sha256sum "$patch_file" > "$out/candidate-patch.sha256"
compare=scripts/benchmarks/reference/compare.py
args=(run "$row" --base "$comparison_base" --repeats 3 --root "$scratch/cache" --out "$scratch/official")
printf '%q ' python "$compare" "${args[@]}" > "$out/command.txt"
printf '\n' >> "$out/command.txt"
if python - "$out/resource-use.txt" "$compare" "${args[@]}" <<'PYCODE' 2>&1 | tee "$out/run.log"
import json
import resource
import subprocess
import sys
from pathlib import Path

output, *command = sys.argv[1:]
status = subprocess.call([sys.executable, *command])
usage = resource.getrusage(resource.RUSAGE_CHILDREN)
Path(output).write_text(json.dumps({"max_single_process_rss_kib": usage.ru_maxrss,
                                    "child_user_seconds": usage.ru_utime,
                                    "child_system_seconds": usage.ru_stime}, indent=2) + "\n")
raise SystemExit(status)
PYCODE
then
  status=0
else
  status=$?
fi
if test -f "$scratch/official/result.json"; then
  cp "$scratch/official/result.json" "$out/result.json"
  python "$compare" report "$scratch/official" > "$out/report.txt" || true
fi
exit "$status"
