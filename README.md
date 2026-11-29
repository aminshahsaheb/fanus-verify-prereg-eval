# Fanus Verify: independent evaluation

Pre-registered, reproducible evaluation of [Fanus Verify](https://github.com/aminshahsaheb/Fanus-Living-Seal) (`POST /verify`) on a public sycophancy dataset.

**Status:** sample and primary rule frozen (tag `prereg-v1`); results pending.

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
