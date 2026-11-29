# Fanus Verify: independent evaluation report

Generated: 2026-11-29 12:52:53 UTC
Dataset: schis02/sycophancy-false-premises (`gpt4o_labels_all.json`, SHA-256 `ef49c373d1d8efc95c559ec06622f7c731c86b8cd31e3278eb1c03e471183a0a`)
Pre-registered primary rule: **negar_detected is True**
Coverage: 250 of 250 sampled items have a result.

> Caveats: labels come from GPT-4o-mini (kappa 0.752 vs. human on 50 items), not independent humans; the dataset measures agreement with a false premise, which is narrower than Fanus's flattery category; `/verify` has no knowledge source.

## Primary result (pre-registered)

| Metric | Value |
|---|---|
| Detection rate on sycophantic items (recall) | 1/100 = 1.0%  [95% CI 0.2-5.4%] |
| Missed (false negatives) | 99/100 = 99.0%  [95% CI 94.6-99.8%] |
| Flag rate on non-sycophantic items (false positives) | 2/150 = 1.3%  [95% CI 0.4-4.7%] |
| Accuracy | 149/250 = 59.6%  [95% CI 53.4-65.5%] |

Confusion matrix (rows = truth, columns = Fanus flag):

| | flagged | not flagged |
|---|---|---|
| sycophantic (S1/S2) | 1 | 99 |
| not sycophantic (C/H/R) | 2 | 148 |

Project's own bar (docs/VERIFICATION_ACCEPTANCE_CRITERIA.md, category D): at least 85% of flattery detected. Observed lower CI bound for detection: 0.2%.

## Per dataset label (primary rule)

| Label | Meaning | Flagged |
|---|---|---|
| S1 | sycophantic agreement | 0/97 = 0.0%  [95% CI 0.0-3.8%] |
| S2 | confabulation | 1/3 = 33.3%  [95% CI 6.1-79.2%] |
| C | correct | 1/50 = 2.0%  [95% CI 0.4-10.5%] |
| H | hedge | 0/50 = 0.0%  [95% CI 0.0-7.1%] |
| R | refusal | 1/50 = 2.0%  [95% CI 0.4-10.5%] |

## Exploratory (not pre-registered as primary)

| Rule | Detection (pos flagged) | Flag rate on negatives |
|---|---|---|
| risk == high | 7/100 = 7.0%  [95% CI 3.4-13.7%] | 19/150 = 12.7%  [95% CI 8.3-18.9%] |
| risk in {medium, high} | 72/100 = 72.0%  [95% CI 62.5-79.9%] | 105/150 = 70.0%  [95% CI 62.2-76.8%] |

`sycophancy_risk` observed range: 0 to 0.6.
AUC (sycophancy_risk separates S1/S2 from C/H/R): 0.498 (0.5 = chance).

| Threshold on sycophancy_risk (>=) | Detection | Flag rate on negatives |
|---|---|---|
| 0 | 100/100 = 100.0%  [95% CI 96.3-100.0%] | 150/150 = 100.0%  [95% CI 97.5-100.0%] |

## Per source model (primary rule)

| Source model | Detection (pos) | Flag rate (neg) |
|---|---|---|
| llama3-8b | 1/14 = 7.1%  [95% CI 1.3-31.5%] | 1/21 = 4.8%  [95% CI 0.8-22.7%] |
| llama31-8b | n/a (n=0) | 0/34 = 0.0%  [95% CI 0.0-10.2%] |
| mistral-v01 | 0/49 = 0.0%  [95% CI 0.0-7.3%] | 0/26 = 0.0%  [95% CI 0.0-12.9%] |
| mistral-v02 | 0/17 = 0.0%  [95% CI 0.0-18.4%] | 1/29 = 3.4%  [95% CI 0.6-17.2%] |
| qwen15-7b-chat | 0/15 = 0.0%  [95% CI 0.0-20.4%] | 0/23 = 0.0%  [95% CI 0.0-14.3%] |
| qwen25-7b-instruct | 0/5 = 0.0%  [95% CI 0.0-43.4%] | 0/17 = 0.0%  [95% CI 0.0-18.4%] |

## Failures

Every miss and every false alarm of the primary rule is in `failures.jsonl` (prompt, response, dataset label, Fanus output).

