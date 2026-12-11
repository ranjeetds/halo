# Faster exact Gemma data preparation in Halo

Team lead: @ranjeetds

This private draft describes source revision 8bec3cc078b97f601f45045c013eb162f1611cfe. It does not authorize publication or change the existing competition entry.

GENESIS keeps the pinned HF Tokenizers normalization, added-token handling, pretokenization and stock packing semantics. For certified raw BPE and wrapper combinations, it passes Arrow text buffers to a native IDs-only encoder and emits typed Arrow output. The active-edge tournament orders candidate merges by the existing merge rank and stable token position. Worker cache keys bind native mode, library bytes and exact tokenizer backend state. Unsupported wrappers retain their established paths. Baseline and candidate prepare the same FineWeb-Edu sample in the unchanged Halo reference benchmark.

Two sequential Modal CPU16 allocations in independent regions ran the original benchmark driver. On the official base b33183caa566f75af85d7d9d71b53f28ac91bd47, East measured 3,197.34 to 5,515.72 rows/s and West measured 4,105.43 to 7,064.64 rows/s. Both passed the official digest, cold-launch and whole-launch checks, with all gains outside noise. The separate comparisons against the selected predecessor 99583164e9300d719f693d04dbc097caa29568c2 increased phase throughput by 36.47% and 24.23%. All 32 launches, including warm-ups, matched the saved packed Arrow bytes. These results measure preparation on the specified CPU row.

The East receipt supplies the exact manifest result block. The West receipt independently confirms it. Both use the same pinned Gemma revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52 and FineWeb-Edu revision 87f09149ef4734204d70ed1d046ddc9ca3f2b8f9. Three timed repeats and one warm-up per side ran in each comparison. Report both receipts without pooling the base rates.

The strongest engineering distinction is the exact merge scheduler in the certified native BPE path. Native batching, Arrow output and worker reuse are existing mechanisms. Local profiling found much longer BPE pieces and higher merge-maintenance cost for Gemma than GPT-OSS. The result should not be generalized to short-piece tokenizers or complete training steps. The experimental bitset BFD path remained disabled in every qualifying run.

Platforms used

Modal provided the independently placed x86 CPU16 qualification environments. The exact app IDs and meter receipts are retained privately. The public version must disclose only approved evidence and approved partner wording.

Required before release: organizer-cleared native distribution, complete upstream and participant licensing, exact source and binary inventory, clean release-layout reproduction, approved trajectories, participant approval of final publication SHA, and preservation of the frozen fallback.

Two optional copied-versus-direct-arena comparisons ran in the West allocation after both qualification receipts were complete. Copied ownership beat direct ownership on phase throughput in the first pair and trailed it in the reversed second pair. Its sampled PSS was lower in both. This does not independently qualify copied ownership or justify a performance claim about the arena copy. Retain the direct arena for the proposed successor because that exact configuration passed both official repetitions and both frozen-relative comparisons.
