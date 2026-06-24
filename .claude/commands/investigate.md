---
name: investigate
description: Run a full investigation on a gearbox recording. Investigates the recording, loads results, and presents findings in analyst voice with evidence and confidence scores.
argument-hint: '<recording-id>  (e.g., D7 or H3)'
allowed-tools: Bash, Read, Glob
---

Run a complete investigation on the specified recording.

## Steps

1. **Resolve path** — map the argument to the correct file path:
   - D1–D10 → `data/Damaged/D$ARGUMENTS.mat`
   - H1–H10 → `data/Healthy/H$ARGUMENTS.mat`
   - If `.mat` is already in argument, use as-is

2. **Run investigation:**
   ```bash
   python -m src.gearbox_analyst investigate data/Damaged/$ARGUMENTS.mat --output reports/
   ```

3. **Load results** — find the latest case_store entry:
   ```bash
   python -m src.gearbox_analyst case-store --latest
   ```
   Or use Glob to find the most recent JSON: `case_store/*.json`

4. **Present findings** in this format:

```
Investigation: [recording]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Condition: [HEALTHY / DAMAGED]
Risk Level: [LOW / MEDIUM / HIGH / CRITICAL]

Top Hypothesis: [failure mode] ([confidence] — [HIGH/MEDIUM/LOW])
  [1-sentence mechanism description]

Alternatives:
  2. [failure mode] ([confidence])
  3. [failure mode] ([confidence])

Key Evidence:
  [E-ID] [finding description]
  [E-ID] [finding description]
  [E-ID] [finding description]

Sensor Summary:
  Alarm:  [sensors above threshold]
  Alert:  [sensors near threshold]
  Normal: [sensors within baseline]

ISO 20816: Zone [A/B/C/D] — [implication]

Recommendation:
  [Clear next action: monitor / inspect / replace / shutdown]
  Timeline: [immediate / within days / within weeks]
```

5. **Offer follow-ups:**
   > "Ask me: Why is confidence X? / What would increase confidence? / Are there contradictions? / Compare this to [other case]"
