# opt-hf private technical review

Official workload qwen3-4b-tokenization-cpu16.
Frozen commit 173427767fdf13e3ca4ef96522a63a0b7fff2b31 against b33183caa566f75af85d7d9d71b53f28ac91bd47.

The frozen manifest and submission description contain the reproduction command and registered result.
Each receipt directory contains its correctness checks in result.json and its command in command.txt.

## Judged CPU16 results

Text tokens/s. Initial gain 13.36%. Independent evidence 15.08%.

Batches plain raw-text tokenization and keys the cache on tokenizer behavior. Chat-template rows and model execution are outside the measured change.

The retained official comparisons verify inputs, batch digests, cold launches and whole-launch behavior. See the per-run receipt for exact timings and noise thresholds.

## Evidence at the frozen commit

- [competition/e010-evidence/qwen/report.txt](e010-evidence/qwen/report.txt)
- [competition/e010-evidence/qwen-confirm/report.txt](e010-evidence/qwen-confirm/report.txt)

[Production diff](production.patch) · Measured results and limitations (retained in the original research record)

These are CPU16 preparation measurements. They do not establish GPU training throughput.

## Platforms used

Modal ran the CPU16 reference confirmation on isolated 16-core workers, with interleaved base and candidate processes and recorded digests and launch checks.

The checked-in result block retains one complete, previously reported official run. Independent runs are evidence in their own right.
The public writeup URL and any qualifying sanitized agent trajectories are pending.

## Correctness rebenchmark

The registered result uses the full official comparison for the revised code. The earlier result is historical evidence. [Selected report](e013-rebenchmark/report.txt)

## E014 independent evidence

The complete E013 corrected result remains selected; the E014 repeat is retained independently.

[Full receipt](e014-independent/report.txt)

The private trajectory archive is a screened action excerpt. It is staged for review and is not listed as a qualifying trajectory.
