---
name: compare
description: Compare two or more gearbox recordings to analyze degradation progression. Investigates each recording and produces a side-by-side comparison with trend analysis and risk trajectory.
argument-hint: '<recording-id-1> <recording-id-2>  (e.g., D1 D9 or D3 D7)'
allowed-tools: Bash, Read, Glob
---

Compare two gearbox recordings to analyze degradation progression and failure lifecycle.

## Steps

Parse the two recording IDs from the arguments (e.g., "D1 D9").

1. **Investigate first recording:**
   ```bash
   python -m src.gearbox_analyst investigate data/Damaged/D[ID1].mat --output reports/
   ```
   Load results from case_store.

2. **Investigate second recording:**
   ```bash
   python -m src.gearbox_analyst investigate data/Damaged/D[ID2].mat --output reports/
   ```
   Load results from case_store.

3. **Extract comparison metrics** from each case:
   - `screening.rms_per_sensor` → RMS for AN7, AN9, AN6
   - `hypotheses[0]` → top failure mode + confidence
   - Overall condition (healthy/damaged/critical)

4. **Present comparison:**

```
DEGRADATION COMPARISON: [Case1] vs [Case2]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SENSOR RMS COMPARISON:
Sensor │ [Case1]  │ [Case2]  │ Change
───────┼──────────┼──────────┼────────
AN7    │ [x.xG]   │ [x.xG]   │ +XX%
AN9    │ [x.xG]   │ [x.xG]   │ +XX%
AN6    │ [x.xG]   │ [x.xG]   │ +XX%

HYPOTHESIS EVOLUTION:
  [Case1]: [failure mode] ([confidence]) — [stage]
  [Case2]: [failure mode] ([confidence]) — [stage]
  Change:  [same failure / new failure mode / escalated confidence]

DEGRADATION TREND:
  RMS growth: +XX% over [N] steps
  Confidence change: +X.XX
  Stage progression: [early → intermediate → advanced → catastrophic]

KEY TRANSITION ANALYSIS:
  [What changed between the two cases, and why]

RISK TRAJECTORY:
  [Case1]: [GREEN/YELLOW/ORANGE/RED] — [action]
  [Case2]: [GREEN/YELLOW/ORANGE/RED] — [action]

MAINTENANCE IMPLICATION:
  [Concrete recommendation based on comparison findings]
```

5. **Lifecycle narrative** — explain the physical story from case 1 to case 2 in 3–5 sentences.
