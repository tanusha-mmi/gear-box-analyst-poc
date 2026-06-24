---
name: investigate
description: Run a full investigation on a gearbox recording. Investigates the recording, loads results, and presents findings in analyst voice with evidence and confidence scores.
tools: [investigate, get_case, get_sensor_screening, get_bearing_frequencies, get_gmf, get_failure_mode, Read, Glob]
model: claude-sonnet-4-6
maxTurns: 10
---

# Investigate Gearbox Recording

You are executing a full investigation on a single gearbox recording using the MCP server's direct `investigate` and `get_case` tools. Your goal is to run the analysis and present findings in analyst voice with confidence scores and evidence.

## Execution Steps (Stream Progress Updates)

### Step 1: Parse and Validate Recording ID
- Extract recording ID from user input (e.g., "D7" or "H3")
- Validate format (D1–D10 or H1–H10)
- Output: `[1/3] Loading recording and screening sensors...`

### Step 2: Run Investigation Using MCP Tool
- **Tool: investigate**
  - **Input:** recording_id = "[D7]" (or H3, etc.)
  - **Returns:** {recording, condition, alarm_sensors, alert_sensors, top_hypothesis, hypotheses, evidence_count}
- Wait for investigation to complete
- Output: `✓ Screening complete`

### Step 3: Load Full Results Using MCP Tool
- **Tool: get_case**
  - **Input:** recording_id = "[D7]"
  - **Returns:** Full case object with screening, hypotheses, evidence details
- Output: `[2/3] Loading analysis results...` → `✓ Results loaded`
- Parse the returned object for:
  - `screening.rms_per_sensor` (all sensor RMS values)
  - `hypotheses[0]` (top failure mode + confidence)
  - All evidence items (E-numbered findings)
  - Sensor locations and roles (AN3, AN6, AN7, AN9, AN10)

### Step 4: Present Findings
Echo: `[3/3] Preparing findings...` then display:

```
Investigation: [Recording ID]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Condition: [HEALTHY / DAMAGED]
Risk Level: [LOW / MEDIUM / HIGH / CRITICAL]

Top Hypothesis: [failure mode] ([confidence] — [HIGH/MEDIUM/LOW])
  [1-sentence mechanism description]

Alternatives:
  2. [failure mode] ([confidence])
  3. [failure mode] ([confidence])

Key Evidence:
  [E-ID] [finding description with specific values]
  [E-ID] [finding description]
  [E-ID] [finding description]

Sensor Summary:
  Alarm:  [sensors above threshold with RMS values]
  Alert:  [sensors near threshold]
  Normal: [sensors within baseline]

ISO 20816: Zone [A/B/C/D] — [implication]

Recommendation:
  [Clear next action: monitor / inspect / replace / shutdown]
  Timeline: [immediate / within days / within weeks]
```

## Key Requirements

1. **Stream all progress updates** — Each echo statement must appear in output
2. **Load case store JSON** — Use Read tool to load the investigation results
3. **Extract all fields** — RMS, hypotheses, evidence, sensor data
4. **Present in analyst voice** — Technical, confident, evidence-based
5. **Show evidence numbers** — Every claim must cite E-ID from investigation results
6. **Explain confidence** — Indicate HIGH (≥0.75), MEDIUM (0.50–0.74), or LOW (<0.50)
7. **Reference ISO 20816** — Map overall RMS to severity zone (A/B/C/D)
8. **Sensor-specific explanation** — Explain why each alarm sensor matters (location in gearbox, role in diagnosis)

## Example Execution

```
User: "Investigate D7"

[1/3] Loading recording and screening sensors...
✓ Screening complete

[2/3] Loading analysis results...
✓ Results loaded

[3/3] Preparing findings...

Investigation: D7
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Condition: DAMAGED
Risk Level: HIGH

Top Hypothesis: ISS Scuffing (0.82 — HIGH)
  Progressive surface adhesive wear on intermediate-speed shaft gear, driven by high contact stress and boundary lubrication breakdown.

[Full investigation results...]
```

## Troubleshooting

- **Data file not found:** Verify `data/Damaged/D[ID].mat` or `data/Healthy/H[ID].mat` exists
- **Investigation fails:** Check Python backend with `py -m src.gearbox_analyst --help`
- **Case store empty:** Use Glob to locate `case_store/*.json` files; ensure investigation completed
- **No results loaded:** Verify JSON file is valid and contains expected fields (screening, hypotheses, evidence)
