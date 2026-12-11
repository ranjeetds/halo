# GENESIS DictReader contract learning

Branch `ft-gemma` in the participant's public fork. Team lead and sole participant: @ranjeetds. Participant acknowledgment is recorded on the registered competition branch.

Native Halo SFT on 320 verified training messages improved exact in-contract extraction from 46/96 to 74/96, or 29.17 percentage points. All three separately invoked evaluation seeds reproduced this result. Both arms scored 0/96 on broader CSV structures. See the evaluation locator, reproducibility instructions and writeup in the manifest.

The pinned Google Gemma base uses Apache 2.0. Python documentation supplied the CSV specification. Modal hosted training and evaluation; Firecrawl supplied source lineage for half of the training prompts. Coding agent: Codex (GPT-6).

### Cold training reproduction

The exact command completed in 137.548231 seconds on one B200, measured from process start before the dataset export through SFT exit and checkpoint write. The export contained 320 rows, the run completed 64 optimizer updates and the reproduced adapter digest matched the original selected artifact. The original qualified adapter remains the submitted model.

### Platforms used

Lovable implements the six-workflow GENESIS Performance Laboratory, including the selected Gemma evidence review and reproducibility demonstrations. [Demonstration](https://pixel-perfect-replay-23075.lovable.app).
