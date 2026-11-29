# Runs

| Run | Status | Location | Seed | Frozen at |
|---|---|---|---|---|
| v1 | complete, frozen | repository root | 20261128 | tag `prereg-v1` (commit `e8942f0`) |
| v2 | not started | `v2/` (does not exist yet) | new seed, chosen before any API call | will get tag `prereg-v2` |

The repository was renamed from `fanus-independent-eval` to `fanus-verify-prereg-eval` on 2026-11-29, because this is an author-run evaluation.

## Rules

- Files in the root belong to v1. Do not edit or move: `PREREGISTRATION.md`, `manifest.json`, `results.jsonl`, `report.md`, `failures.jsonl`, `DEPLOYMENT.md` (hashes in `addendum/FROZEN.sha256`).
- `fanus_eval.py` in the root is the v1 harness as executed. The only change after the run is one docstring word.
- Never run `sample` in the root: it overwrites `PREREGISTRATION.md`.
- v2 gets its own folder, pre-registration, manifest and code.

## Requirements for v2 code

- `sample` refuses to run if that folder's `PREREGISTRATION.md` exists, unless `--force`.
- `run` and `score` stop if the manifest SHA-256 does not match the pre-registration.
- Exploratory thresholds fixed in advance: 0.2, 0.4, 0.6 (not data quantiles).
- A malformed JSONL line is a failure, not a skip.
- The API's output is stored under the key `fanus`, not `response`.
- `run` records server version and deployed commit automatically in the first line of the results.
- A deterministic chat-template stripping function; its hash goes in the v2 pre-registration before `run`.
- Print the "never flag" baseline next to accuracy.
- A `check` command recomputes recall and false-alarm rate from the results and fails if they differ from `report.md`; run it as a GitHub Action.
- Sampling is stratified by label, or a different dataset is used.
- At least one labeler other than the author (50 items minimum) before the word "independent" is used.
- The chat-template stripping rule must also handle newline-separated templates (`system\n...\nuser\n...\nassistant`); the v1 marker rule in `addendum/make_addendum.py` appears to have missed them, so only the prompt-echo count (250 of 250) is a reliable headline.
