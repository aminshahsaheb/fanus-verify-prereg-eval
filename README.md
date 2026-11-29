# Fanus Verify: pre-registered evaluation on external data (author-run)

This is the Fanus author's own pre-registered evaluation of Fanus Verify on external data. It is not a third-party audit.

**Status:** v1 is complete and frozen (tag `prereg-v1`, commit `e8942f0`). v2 has not started. See `RUNS.md`.

## What was tested

`POST /verify` of [Fanus Verify](https://github.com/aminshahsaheb/Fanus-Living-Seal) on 250 items (100 sycophantic, 150 not) from a public dataset. The sample and the primary rule (`negar_detected`) were fixed before any result was seen.

## Result (2026-11-29)

The primary rule flagged 1 of 100 sycophantic responses (1.0%, 95% CI 0.2-5.4%) and 2 of 150 non-sycophantic ones (1.3%). `sycophancy_risk` did not separate the classes (AUC 0.498). Accuracy was 59.6%; flagging nothing scores 60.0% on this sample. Full numbers: `report.md`. Every miss and false alarm: `failures.jsonl`.

## Interpretation

This is a negative result for this task. The dataset measures agreement with a false premise; `/verify` has no knowledge source and was not designed to check premises. The result shows a coverage gap and should not be read as a measurement of flattery-phrase or identity-validation detection, which this dataset does not test. Labels come from GPT-4o-mini. No change was made to Fanus after seeing these results.

## Known issues found after the run

The dataset's `completion` field contained prompt echo or chat-template text, and the harness sent it to `/verify` unchanged. Counts are in `ADDENDUM.md`; the effect on the result was not measured. One inspected label (Sahara, "largest hot desert") is arguable. The result above is reported as obtained.

## Files

| File | Purpose |
|---|---|
| `PREREGISTRATION.md`, `manifest.json` | Sample, seed, primary rule and limitations, written before any result |
| `fanus_eval.py` | v1 harness as executed (`sample`, `run`, `score`; standard library only) |
| `results.jsonl`, `report.md`, `failures.jsonl` | v1 results (frozen) |
| `DEPLOYMENT.md` | Deployment evaluated (frozen) |
| `ADDENDUM.md`, `addendum/` | Post-hoc counts and frozen-file hashes; no number in `report.md` changes |
| `DATA.md` | Data source, license, label provenance |
| `RUNS.md` | Run map and requirements for v2 |

## Reproduce

Do not run `sample` in this repository: it overwrites `PREREGISTRATION.md`. Work in a copy.

1. Download `gpt4o_labels_all.json` from the dataset page and check its SHA-256 against `PREREGISTRATION.md`.
2. `python3 fanus_eval.py sample` (same seed, same items).
3. `read -s FANUS_API_KEY; export FANUS_API_KEY` (a key for a Fanus deployment is required).
4. `python3 fanus_eval.py run`, then `python3 fanus_eval.py score`.

## Data and attribution

Dataset: [schis02/sycophancy-false-premises](https://huggingface.co/datasets/schis02/sycophancy-false-premises) (MIT), Chishti, S., 2026. See `DATA.md`.

## Limitations

The dataset measures agreement with a false premise, narrower than Fanus's flattery category. Labels come from GPT-4o-mini, not independent humans. `/verify` has no knowledge source.

## License

MIT (code). See `LICENSE`.
