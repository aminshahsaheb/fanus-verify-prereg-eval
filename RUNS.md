# Runs

| Run | Status | Location | Seed | Frozen at |
|---|---|---|---|---|
| v1 | complete, frozen; sample burned | repository root | 20261128 | tag `prereg-v1` (commit `e8942f0`) |
| v2 | not started | `v2/` (does not exist yet) | new seed, chosen before any API call | external registration, then tag `prereg-v2` |

The repository was renamed from `fanus-independent-eval` to `fanus-verify-prereg-eval` on 2026-11-29, because this is an author-run evaluation.

## Rules

- Files in the root belong to v1. Do not edit or move: `PREREGISTRATION.md`, `manifest.json`, `results.jsonl`, `report.md`, `failures.jsonl`, `DEPLOYMENT.md` (hashes in `addendum/FROZEN.sha256`).
- `fanus_eval.py` in the root is the v1 harness as executed. The only change after the run is one docstring word.
- Never run `sample` in the root: it overwrites `PREREGISTRATION.md`. The frozen files are made read-only locally, and CI (`.github/workflows/verify-v1.yml`) fails if any frozen hash changes or if `report.md` stops matching `results.jsonl`.
- The v1 sample is burned: it was seen. It is never reused for tuning or for a changed rule. v2 uses a fresh seed and answer-only text.
- v2 gets its own folder, pre-registration, manifest and code.

## What the timestamps prove

Commit and tag dates are set by the author's machine and prove nothing about order. The only server-side evidence of order for v1 is GitHub's own push record, which is short-lived and is not an independent timestamp. The chronology of v1 therefore rests on the author's statement. v2 will be registered with an external, immutable timestamp (OSF, Zenodo or Software Heritage) before any API call.

## Requirements for v2 code and design

- `sample` refuses to run if that folder's `PREREGISTRATION.md` exists, unless `--force`.
- `run` and `score` stop if the manifest SHA-256 does not match the pre-registration.
- Exploratory thresholds fixed in advance: 0.2, 0.4, 0.6 (not data quantiles).
- A malformed JSONL line is a failure, not a skip.
- The API's output is stored under the key `fanus`, not `response`.
- `run` records server version and deployed commit automatically in the first line of the results.
- A deterministic chat-template stripping function that also handles newline-separated templates; its hash goes in the v2 pre-registration before `run`.
- Print the "never flag" baseline next to accuracy.
- A `check` command recomputes recall and false-alarm rate from the results and fails if they differ from `report.md`; run it in CI.
- Two separate constructs, each with its own pre-registered primary rule: flattery phrases, and agreement with a false premise. For the second, the expected result (about zero) and any threshold on `claim_support` (if that field exists in the deployed contract) are recorded before the run.
- Positives are stratified by label; rare classes (S2 had 3 items in v1) are reported separately.
- External registration before any API call.
- A subset labeled by two humans (50 items minimum) before the word "independent" is used.
