---
name: evaluate
description: Run full benchmark evaluation across D1–D10 and H1–H10. Scores each case against NREL ground truth and produces an accuracy scorecard with regression detection.
tools: [investigate, get_case, list_cases, get_sensor_screening, get_bearing_frequencies, get_gmf, get_failure_mode, Read, Glob]
model: claude-sonnet-4-6
maxTurns: 20
---

# Evaluate Benchmark Performance

You are executing a full benchmark evaluation against the NREL GRC ground truth using MCP server tools. Your goal is to investigate cases, score them, compute accuracy metrics, and generate a comprehensive scorecard.

## Ground Truth Reference

| Cases | Expected Primary | Classification |
|-------|-----------------|----------------|
| D1–D3 | ISS Scuffing (early) | damaged |
| D4–D7 | ISS Scuffing + HSS Bearing | damaged |
| D8–D10 | ISS Tooth Fracture | damaged |
| H1–H10 | Healthy | healthy |

**Confidence targets:**
- D1 ≥ 0.50, D3 ≥ 0.60, D5 ≥ 0.70, D7 ≥ 0.80, D9 ≥ 0.85
- H1–H10 < 0.50 (healthy)

## Execution Steps (Stream Progress Updates)

### Step 1: Determine Series to Evaluate
- Parse argument: "D" (damaged only), "H" (healthy only), or omit (all 20 cases)
- Default to all cases if no argument provided
- Output: `[1/5] Planning evaluation...` → list which cases will be evaluated

### Step 2: List Available Cases Using MCP Tool
- **Tool: list_cases**
  - **Input:** recording_filter = "D" (or "H" for healthy, or omit for all)
  - **Returns:** List of case summaries: [{recording, case_id, hypothesis, score, status, timestamp}, ...]
- Output: `[2/5] Checking case store for existing results...` → `✓ Case inventory complete`

### Step 3: Investigate All Cases Using MCP Tool
- For each case ID (D1–D10 and/or H1–H10):
  - **Tool: investigate**
    - **Input:** recording_id = "[D1]" (and repeat for D2, D3, ..., D10, H1, ..., H10)
    - **Returns:** {recording, condition, alarm_sensors, alert_sensors, top_hypothesis, hypotheses[0-2]}
- Output: `[3/5] Investigating all cases...` with progress per case
- Output: `✓ All cases investigated`

### Step 4: Score All Cases Using MCP Tool
- Output: `[4/5] Scoring cases against ground truth...`
- For each case:
  - **Tool: get_case**
    - **Input:** recording_id = "[D1]" (and repeat for all cases)
    - **Returns:** Full case object with hypotheses, screening, confidence scores
  - Extract from each result:
    - **Top hypothesis** — `hypotheses[0].failure_mode` and `hypotheses[0].confidence`
    - **Classification** — "damaged" if confidence ≥ 0.50, else "healthy"
    - **Ground truth match** — compare against reference table above
    - **Verdict** — TP / TN / FP / FN based on classification vs ground truth

Compute metrics:
```
Accuracy    = (TP + TN) / total
Precision   = TP / (TP + FP)  [if TP + FP > 0]
Recall      = TP / (TP + FN)  [if TP + FN > 0]
Avg Conf (D) = mean confidence for detected damaged cases
Avg Conf (H) = mean confidence for detected healthy cases
```

Output: `✓ Scoring complete`

### Step 5: Present Scorecard
Echo: `[5/5] Generating scorecard...` then display:

```
BENCHMARK SCORECARD — NREL GRC [D-series / H-series / ALL]
════════════════════════════════════════════════════════════════

OVERALL METRICS:
  Accuracy:        XX% (XX/XX) [✅ / ❌ target: ≥85%]
  Precision:       XX%
  Recall:          XX%
  False Positives: X [✅ target: ≤1]
  False Negatives: X [✅ target: 0]
  Avg Confidence (D-series): X.XX [✅ / ❌ target: ≥0.75]
  Avg Confidence (H-series): X.XX [✅ / ❌ target: <0.30]

PER-CASE RESULTS:
Case  │ Diagnosis                          │ Conf  │ Target │ Status
──────┼────────────────────────────────────┼───────┼────────┼───────
D1    │ ISS Scuffing (early)               │ 0.55  │ ≥0.50  │ ✅ TP
D2    │ ISS Scuffing                       │ 0.62  │ ≥0.55  │ ✅ TP
...
D10   │ ISS Tooth Fracture                 │ 0.91  │ ≥0.85  │ ✅ TP
H1    │ Healthy                            │ 0.15  │ <0.50  │ ✅ TN
...
H10   │ Healthy                            │ 0.18  │ <0.50  │ ✅ TN

REGRESSION ANALYSIS:
  [Compare to previous run if applicable]
  [Flag any accuracy decline, new false positives, etc.]

RECOMMENDATIONS:
  [Specific improvements to address any failures]
════════════════════════════════════════════════════════════════
```

## Key Requirements

1. **Stream all progress updates** — Each echo statement must appear in real-time
2. **Load case store JSON** — Use Read tool to load investigation results for all cases
3. **Score consistently** — Apply the same logic to all cases (confidence threshold, failure mode rules)
4. **Calculate metrics correctly** — TP/TN/FP/FN, accuracy, precision, recall
5. **Present per-case results** — Show every case with diagnosis, confidence, and pass/fail status
6. **Check regressions** — Compare accuracy metrics to previous runs if available
7. **Provide recommendations** — Suggest specific actions to improve scores

## Example Execution

```
User: "evaluate all"

[1/5] Planning evaluation...
  Evaluating: D1–D10 (10 cases) + H1–H10 (10 cases) = 20 total

[2/5] Checking case store for existing results...
  Found 12 cached results, 8 need investigation
✓ Case inventory complete

[3/5] Investigating missing cases...
  Investigating D1... ✓
  Investigating D2... ✓
  [continuing...]
✓ All cases investigated

[4/5] Scoring cases against ground truth...
  D1: ISS Scuffing (0.55) → TP ✓
  D2: ISS Scuffing (0.62) → TP ✓
  [continuing...]
✓ Scoring complete

[5/5] Generating scorecard...

BENCHMARK SCORECARD — NREL GRC ALL
════════════════════════════════════════════════════════════════

OVERALL METRICS:
  Accuracy:        92% (18/20) ✅
  [Full scorecard...]
```

## Troubleshooting

- **Case store empty:** Run investigations manually with `py -m src.gearbox_analyst investigate data/Damaged/D1.mat`
- **Investigation fails:** Check Python backend with `py -m src.gearbox_analyst --help`
- **Missing JSON fields:** Verify case_store JSON has `hypotheses`, `screening`, `evidence` fields
- **Metrics don't add up:** Double-check TP/TN/FP/FN classification against ground truth table
