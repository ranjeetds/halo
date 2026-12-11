# opt-nemotron private technical review

Official workload nemotron-3.5-lightning-tokenization-cpu16.
Frozen commit 94f171a44fae3050685b9dc66bc2a846971617c2 against b33183caa566f75af85d7d9d71b53f28ac91bd47.

The frozen manifest and submission description contain the reproduction command and registered result.
Each receipt directory contains its correctness checks in result.json and its command in command.txt.

## Judged CPU16 results

Text tokens/s. Initial gain 24.65%. Independent evidence 20.02%.

Filters rows using Arrow-compatible columns before materializing Python token lists. Unsupported layouts use the stock path.

The retained official comparisons verify inputs, batch digests, cold launches and whole-launch behavior. See the per-run receipt for exact timings and noise thresholds.

## Evidence at the frozen commit

- [competition/e011-evidence/report.txt](e011-evidence/report.txt)
- [competition/e012-confirmation/nemotron-arrow-independent/report.txt](e012-confirmation/nemotron-arrow-independent/report.txt)

[Production diff](production.patch) · Measured results and limitations (retained in the original research record)

These are CPU16 preparation measurements. They do not establish GPU training throughput.

## Platforms used

Modal ran the CPU16 reference confirmation on isolated 16-core workers, with interleaved base and candidate processes and recorded digests and launch checks.

The checked-in result block retains one complete, previously reported official run. Independent runs are evidence in their own right.
The public writeup URL and any qualifying sanitized agent trajectories are pending.

## Correctness rebenchmark

The registered result uses the full official comparison for the revised code. The earlier result is historical evidence. [Selected report](e013-rebenchmark/report.txt)

[Same-host corrected-versus-historical attribution](e014-same-host/report.txt) uses a participant-code base and is not the manifest result.

## E014 independent evidence

E014 independent official repeat on the exact corrected patch.

[Full receipt](e014-independent/report.txt)

The private trajectory archive is a screened action excerpt. It is staged for review and is not listed as a qualifying trajectory.
