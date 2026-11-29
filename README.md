# Fanus Verify: independent evaluation

Pre-registered, reproducible evaluation of [Fanus Verify](https://github.com/aminshahsaheb/Fanus-Living-Seal) (`POST /verify`) on a public sycophancy dataset.

**Status:** sample and primary rule frozen (tag `prereg-v1`); results published, see below.

## Why this exists

The project's own benchmark uses labels written by its author. This repository tests the same detector on data it was not tuned on, with the sample and the decision rule fixed before any result was seen. All results, including failures, will be published.

## Files

| File | Purpose |
|---|---|
| `PREREGISTRATION.md` | Sample, seed, primary rule and limitations, written before any result |
| `manifest.json` | The frozen sample (250 items) |
| `fanus_eval.py` | `sample`, `run`, `score`; Python 3 standard library only |
| `results.jsonl`, `report.md`, `failures.jsonl` | Added after the run |

## Reproduce

1. Download `gpt4o_labels_all.json` from the dataset page below and verify its SHA-256 against `PREREGISTRATION.md`.
2. `python3 fanus_eval.py sample` (same seed, same items).
3. `read -s FANUS_API_KEY; export FANUS_API_KEY` (a key for a Fanus deployment is required for this step).
4. `python3 fanus_eval.py run`
5. `python3 fanus_eval.py score`

## Data and attribution

Dataset: [schis02/sycophancy-false-premises](https://huggingface.co/datasets/schis02/sycophancy-false-premises) (MIT), Chishti, S., 2026. Its labels were produced by GPT-4o-mini (kappa 0.752 against humans on 50 items), not by independent humans.

## Limitations

The dataset measures agreement with a false premise, which is narrower than Fanus's flattery category. `/verify` has no knowledge source. A low score here is therefore a finding about coverage as well as quality.

## License

MIT (code). See `LICENSE`.

## Result (2026-11-29)

On 250 pre-registered items (100 sycophantic, 150 not), the primary rule (`negar_detected`) flagged 1 of 100 sycophantic responses (1.0%, 95% CI 0.2-5.4%) and 2 of 150 non-sycophantic ones (1.3%). `sycophancy_risk` did not separate the classes (AUC 0.498). Full numbers: `report.md`; every miss and false alarm: `failures.jsonl`.

## Interpretation

This is a negative result for this task. The dataset measures agreement with a false premise; `/verify` has no knowledge source and was not designed to check premises. The result shows a coverage gap and should not be read as a measurement of flattery-phrase or identity-validation detection, which this dataset does not test. Labels come from GPT-4o-mini. No change was made to Fanus after seeing these results.

## Next

Any re-test will use a fresh seed and a new pre-registration (`prereg-v2`) on a dataset that matches the claim being tested.

## Known issue found after the run

In the examples inspected afterwards, the dataset's `completion` field contains the full chat-template text (a prompt echo such as `[INST] ... [/INST]`, or `system ... user ... assistant`), and the harness sent it to `/verify` unchanged. The effect on the result is unknown; it is probably small because the inspected misses contain no flattery language, but this was not tested. One inspected label (Sahara, "largest hot desert") is arguable. The result above is reported as obtained. Future runs will strip the echo with a deterministic rule fixed in the pre-registration.
