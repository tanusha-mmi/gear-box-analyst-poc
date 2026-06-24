---
name: evaluate
description: Run full benchmark evaluation across D1–D10 and H1–H10. Scores each case against NREL ground truth and produces an accuracy scorecard with regression detection.
argument-hint: '[series]  (D for damaged only, H for healthy only, omit for all 20 cases)'
allowed-tools: Bash, Read, Glob
---

Run benchmark evaluation against NREL GRC ground truth.

## Ground Truth Reference

| Cases | Expected Primary | Classification |
|-------|-----------------|----------------|
| D1–D3 | ISS Scuffing (early) | damaged |
| D4–D7 | ISS Scuffing + HSS Bearing | damaged |
| D8–D10 | ISS Tooth Fracture | damaged |
| H1–H10 | Healthy | healthy |

Minimum confidence targets: D1≥0.50, D3≥0.60, D5≥0.70, D7≥0.80, D9≥0.85

## Steps

Determine which series to run from the argument (D / H / both):

### Run Investigations (or load existing)

First check for existing reports:
```bash
dir reports\
```

For missing cases, run investigation:
```bash
python -m src.gearbox_analyst investigate data/Damaged/D1.mat --output reports/
python -m src.gearbox_analyst investigate data/Damaged/D2.mat --output reports/
# ... continue for all needed cases
```

### Load and Score

For each case, load from case_store or reports/, then:
- Classify: damaged if top hypothesis score ≥ 0.50, healthy otherwise
- Identify primary failure mode
- Compare to ground truth table above
- Mark as TP / TN / FP / FN

### Compute Metrics

```
Accuracy    = (TP + TN) / total
Precision   = TP / (TP + FP)
Recall      = TP / (TP + FN)
Avg Conf (D) = mean confidence for TP cases
Avg Conf (H) = mean top-hypothesis score for TN cases
```

## Output Format

```
BENCHMARK SCORECARD — NREL GRC [series]
════════════════════════════════════════════
Accuracy:        XX% (XX/XX) [✅ / ❌]
Precision:       XX%
Recall:          XX%
False Positives: X [✅ target: 0]
False Negatives: X [✅ target: 0]
Avg Conf (D-series): X.XX [✅ / ❌ target: ≥0.75]
Avg Conf (H-series): X.XX [✅ / ❌ target: <0.30]

PER-CASE RESULTS:
Case  │ Diagnosis                  │ Conf  │ Target │ Pass
──────┼────────────────────────────┼───────┼────────┼─────
D1    │ ISS Scuffing               │ 0.55  │ ≥0.50  │ ✅
D2    │ ISS Scuffing               │ 0.60  │ ≥0.55  │ ✅
...
H1    │ Healthy                    │ 0.12  │ <0.50  │ ✅

REGRESSIONS DETECTED: [None / List issues]
RECOMMENDATIONS:     [Actions to improve accuracy]
════════════════════════════════════════════
```
