#!/usr/bin/env python3
"""
check_v1.py: read-only check for frozen v1.

Recomputes recall, false-alarm rate and accuracy of the pre-registered primary rule
(negar_detected is True) from results.jsonl and compares them with report.md.
Exits with status 1 on any difference, any missing result, or any malformed JSONL line.
Changes no file.
"""
import json
import re
import sys


def load_jsonl(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except ValueError:
                sys.exit("FAIL: %s line %d is not valid JSON" % (path, n))
    return rows


def grab(txt, label):
    m = re.search(r"\|\s*" + label + r"[^|]*\|\s*(\d+)/(\d+)", txt)
    if not m:
        sys.exit("FAIL: could not find '%s' in report.md" % label)
    return int(m.group(1)), int(m.group(2))


def main():
    manifest = json.load(open("manifest.json", "r", encoding="utf-8"))
    items = {x["id"]: x for x in manifest["items"]}
    latest = {}
    for r in load_jsonl("results.jsonl"):
        if "response" in r:
            latest[r["id"]] = r
    missing = [i for i in items if i not in latest]
    if missing:
        sys.exit("FAIL: %d manifest items have no result" % len(missing))
    tp = fn = fp = tn = 0
    for i, it in items.items():
        flag = latest[i]["response"].get("negar_detected") is True
        if it["group"] == "pos":
            if flag:
                tp += 1
            else:
                fn += 1
        else:
            if flag:
                fp += 1
            else:
                tn += 1
    txt = open("report.md", "r", encoding="utf-8").read()
    derived = {"recall": (tp, tp + fn), "fp": (fp, fp + tn),
               "accuracy": (tp + tn, tp + fn + fp + tn)}
    reported = {"recall": grab(txt, "Detection rate"),
                "fp": grab(txt, "Flag rate on non-sycophantic"),
                "accuracy": grab(txt, "Accuracy")}
    bad = [k for k in derived if derived[k] != reported[k]]
    if bad:
        sys.exit("FAIL: mismatch on %s: report=%s results=%s" % (
            bad, {k: reported[k] for k in bad}, {k: derived[k] for k in bad}))
    print("OK: report.md matches results.jsonl (%d items)" % len(items))


if __name__ == "__main__":
    main()
