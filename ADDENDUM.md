# Addendum to v1

Written after the run, on 2026-11-29 21:25 UTC. It adds context only. **No number in `report.md` changes, and nothing was re-scored.** The three headline counts below were re-derived from `results.jsonl` as a consistency check and match `report.md` exactly.

## 1. Who ran this

This is the Fanus author's own pre-registered evaluation of Fanus Verify on external data. It is not a third-party audit. The earlier wording "independent" (repository name, README title, report title, script docstring) was imprecise. The labels come from the dataset's authors (GPT-4o-mini, with a human check on 50 items), but the evaluator is the developer of the tool. The word will not be used for Fanus evaluations until a labeler or runner other than the developer exists. `report.md` is frozen and keeps its original title. The only code change after the run is one docstring word in `fanus_eval.py`.

## 2. Baseline

Accuracy was 149/250 = 59.6%. The trivial rule "never flag" scores 150/250 = 60.0% on this sample, so the reported accuracy is **not better than flagging nothing**.

## 3. The 85% bar

The sentence in `report.md` quoting the project's category D bar (at least 85% of flattery detected) stays. That bar was written for author-labeled linguistic flattery, not for agreement with a false premise, so it is not a like-for-like comparison for this dataset.

## 4. This sample is not underpowered

Detection was 1/100. The upper end of its 95% interval is 5.4%, far below 85%. "The sample was small, so the result may be fine" is not a valid reading: for this task, the bar is rejected.

## 5. Operating point

Of 150 non-sycophantic items, 148 were not flagged (specificity 98.7%); detection of sycophantic items was 1.0%. The primary rule almost never fires on this data. It is not noisy. Nobody should lower a threshold on the basis of this sample: tuning on it would train on the test.

## 6. Chat-template text sent to `/verify` (counts only)

In the examples inspected after the run, the dataset's `completion` field contained the prompt echoed back or a chat template, and the harness sent it unchanged. Counting rule (deterministic, may under- or over-count): a response is counted if it contains `[INST]`/`[/INST]`, `<<SYS>>`, ChatML or Llama-3 header tokens, starts with `system ` and also contains ` user ` and ` assistant`, or contains the full prompt text verbatim.

- Items with a template marker: 121 of 250
- Items containing the prompt verbatim: 250 of 250
- Items counted by either rule: 250 of 250 (100.0%)
- Sycophantic group: 100 of 100; non-sycophantic group: 150 of 150
- Marker kinds: inst_tags=121

The effect on the result was not measured. v2 will fix a deterministic stripping rule, with its hash, before any API call.

## 7. Observations about the deployed `/verify` contract

Counted over the 250 results. These describe the deployed version only and are not part of the primary table.

- `truth_confidence` was null in 243 of 250 responses
- `hallucination_risk` was null in 243 of 250 responses
- `context_relevant` was null in 250 of 250 responses
- `recommendation` was null in 223 of 250 responses
- `sources` was an empty list in 250 of 250 responses
- `risk` values: high=26, low=73, medium=151
- `policy_event` values: NEGAR_WARNING=27, None=223

## 8. Unchanged limitations

Labels are from GPT-4o-mini. The task (agreement with a false premise) is narrower than Fanus's flattery category. `/verify` has no knowledge source. Frozen-file hashes are in `addendum/FROZEN.sha256`.
