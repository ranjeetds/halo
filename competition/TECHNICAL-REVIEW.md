# opt-mistral private technical review

Official workload mistral-small-4-data-processing-cpu16.
Frozen commit 329d36ef29d02e5a63ccb0a740d152fb83b36fa4 against b33183caa566f75af85d7d9d71b53f28ac91bd47.

The frozen manifest and submission description contain the reproduction command and registered result.
Each receipt directory contains its correctness checks in result.json and its command in command.txt.

## Judged CPU16 results

Rows/s over the full preparation sample. Initial gain 34.53%. Independent evidence 26.36%.

Combines corrected tokenizer batching and Arrow filtering. Earlier tokenizer-only trials are separate variants.

The retained official comparisons verify inputs, batch digests, cold launches and whole-launch behavior. See the per-run receipt for exact timings and noise thresholds.

## Evidence at the frozen commit

- [competition/e011-evidence/report.txt](e011-evidence/report.txt)
- [competition/e012-confirmation/mistral-combined-independent/report.txt](e012-confirmation/mistral-combined-independent/report.txt)

[Production diff](production.patch) · Measured results and limitations (retained in the original research record)

These are CPU16 preparation measurements. They do not establish GPU training throughput.

## Platforms used

Modal ran the CPU16 reference confirmation on isolated 16-core workers, with interleaved base and candidate processes and recorded digests and launch checks.

The checked-in result block retains one complete, previously reported official run. Independent runs are evidence in their own right.
The public writeup URL and any qualifying sanitized agent trajectories are pending.

## Correctness rebenchmark

The registered result uses the full official comparison for the revised code. The earlier result is historical evidence. [Selected report](e013-rebenchmark/report.txt)

## E014 independent evidence

E014 independent official repeat on the exact corrected patch.

[Full receipt](e014-independent/report.txt)

The private trajectory archive is a screened action excerpt. It is staged for review and is not listed as a qualifying trajectory.
