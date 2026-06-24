---
name: question-taxonomy
description: 10-level question taxonomy for gearbox diagnostic questions. Defines routing logic, response frameworks, and specialist delegation rules. Load this skill when routing or answering multi-level diagnostic questions.
argument-hint: '[level or "help"]'
allowed-tools: []
---

# Question Taxonomy Skill

This skill defines the 10-level framework for classifying and answering gearbox diagnostic questions, from basic diagnosis (Level 1) through expert challenge protocol (Level 10).

## Level Overview

| Level | Type | Specialist | Example |
|-------|------|-----------|---------|
| 1 | Basic diagnosis | Reliability Engineer | "What's wrong with D7?" |
| 2 | Sensor-level | Signal Processing | "Which sensor has highest RMS?" |
| 3 | Signal processing | Signal Processing | "Show dominant frequencies in AN7" |
| 4 | Bearing diagnosis | Bearing Specialist | "Is this BPFO damage?" |
| 5 | Gear diagnosis | Gearbox Specialist | "Does this look like scuffing?" |
| 6 | Trend analysis | RE + Comparison Workflow | "Compare D1 vs D9" |
| 7 | Dataset knowledge | Knowledge + Evaluation | "How accurate are we on D1–D10?" |
| 8 | Physics/standards | Knowledge Specialist | "What causes sideband modulation?" |
| 9 | Risk/maintenance | Reliability Engineer | "Should I shut down?" |
| 10 | Challenge/roleplay | Reliability Engineer | "Why might you be wrong?" |

## Routing Decisions

**Single specialist** (Levels 2–5, 8–9):
Route directly to the one specialist. They answer and report back.

**Multi-specialist** (Level 6–7):
Level 6: RE orchestrates comparison workflow (calls backend for each recording)
Level 7: Knowledge Specialist + Evaluation Specialist both contribute

**RE handles directly** (Levels 1, 9, 10):
No delegation needed — reliability engineer handles with skills loaded

## Level 1 — Response Template

```
Condition: DAMAGED (high confidence)

Top Hypothesis: ISS Gear Scuffing (0.82 — HIGH)
  Evidence: [E001] AN7 2.1G alarm, [E042] GMF at 2,347 Hz, [E048] sidebands ±30 Hz

Alternatives:
  2. HSS Bearing Outer Race: 0.68 (MEDIUM)
  3. Gear Wear: 0.28 (LOW)

ISO 20816: Zone C (6.8 mm/s) — Replace within 1 operating week

Recommendation: Schedule gearbox replacement. Monitor AN7, AN9 daily.
```

## Level 10 — Challenge Protocol Template

```
Current Hypothesis: ISS Scuffing (0.82)

CHALLENGE — Arguments Against:
1. Sensor bias: Is AN7 alarm unique to ISS? Could structural resonance cause this?
2. Kurtosis ambiguity: 4.2 is moderate — consistent with both scuffing and early bearing
3. Sideband alternative: ±30 Hz sidebands could indicate HSS shaft modulation, not ISS

Second-Best Hypothesis: HSS Bearing (0.68)
  Why lower: BPFO peaks present but 0.14 confidence gap vs scuffing
  What would flip it: kurtosis > 6 + BPFO harmonics in raw FFT (not just envelope)

Weakest Evidence Link: [E047] envelope kurtosis 4.2 — ambiguous, supports both

Verdict: Confidence of 0.82 is justified but conservative; reducing to 0.75 if challenged
```

## Follow-Up Question Handling

After an investigation, follow-up questions reference prior results:

| Follow-up Pattern | Action |
|-------------------|--------|
| "Why is confidence only X?" | Explain evidence count, tier quality, contradictions |
| "What would increase confidence?" | List missing analyses or sensors |
| "Are there contradictions?" | List opposing_evidence items from case store |
| "What's your second-best?" | Rank hypotheses[1] with evidence comparison |
| "Why is AN7 the key sensor?" | Explain sensor location + role in diagnosis |
| "What would flip your diagnosis?" | State the single most refuting evidence type |

## Roleplay Personas

| Request | Persona | Unique Perspective |
|---------|---------|-------------------|
| "Act as CAT-III analyst" | ISO 20816 expert | Severity zones, standardized protocols |
| "Act as SKF bearing specialist" | Bearing failure expert | BPFO progression, lubrication, spall growth |
| "Act as NREL researcher" | Benchmark expert | Compare to teardown data, ground truth |
| "Act as operations engineer" | Asset manager | Risk vs cost, downtime tradeoffs |
| "Act as gearbox expert" | OEM specialist | ISS design, scuffing root cause, fix options |
