# Fused text preparation

The patch uses the stock per-row processor inside a batched map and preserves accepted
rows in order. It writes only accepted rows to Arrow, removing the follow-up rejection
pass for nonempty text datasets with the configured field. Other modes use the stock path.
The cache key includes the applicable configuration and operation identity.

- [Production patch](e020-evidence/production.patch) has SHA-256 `16b5dcbaf241a98a9e00462a66fe7234038c85c0764000a0dfa33e10bc07d200`.
- [The stock measurement](e020-evidence/stock/result.json) is the manifest source.
- [First frozen comparison](e020-evidence/frozen-first/result.json) and
  [independent frozen comparison](e020-evidence/frozen-confirmation/result.json) each measure
  both arms on their own allocated host. The two direct comparisons were positive,
  with no neutral verdict in these exact candidate repetitions.
- [Native two-host evidence](e020-evidence/cross-host.jsonl) includes private connectivity
  and exact ordered logical contents, features, row counts and token counts for unpacked,
  BFD, BFD-split and wrapped output. The official tool also checked digests and launches.
  Per-node cache preparation was exercised. Intermediate Arrow IPC byte identity is outside
  this measured contract.
- [Reproduction wrapper](e020-evidence/reproduce-comparison.sh) invokes the unchanged official
  kit. Pass the production patch, a fresh output directory and the official row as arguments.
  A fourth argument selects the exact historical frozen production patch for a head-to-head.
  The preserved frozen branch is `genesis-e014-package-opt-gpt-oss`, whose production-only diff against `b33183caa566f75af85d7d9d71b53f28ac91bd47`
  can be staged with `git diff b33183caa566f75af85d7d9d71b53f28ac91bd47 genesis-e014-package-opt-gpt-oss -- halo/`.

Modal provided the isolated CPU16 comparisons and gang-scheduled native validation.
The measured official run used zero GPUs. The CPU-row schema convention carries a numeric
one pending organizer confirmation of the hardware field.
