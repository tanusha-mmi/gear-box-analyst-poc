# Investigation Workflow Reference

## Overview

The investigation workflow is a structured 5-phase approach:

```
Phase 1: Load & Screen → Phase 2: Analyze Alarm Sensors → Phase 3: Specialist Queries → Phase 4: Evidence Synthesis → Phase 5: Report
```

---

## Phase 1: Load & Screen Recording

### What Happens

1. Load .mat file → extract signals (AN3–AN10)
2. Compute RMS for each sensor
3. Compare to healthy baseline (H1–H10 average)
4. Flag sensors exceeding alarm/critical thresholds

### Alarm Logic

```
Normal:   RMS < 1.5× baseline
Alert:    RMS 1.5–2.5× baseline
Alarm:    RMS > 2.5× baseline (investigation priority)
Critical: RMS > 4× baseline (shutdown consideration)
```

### Screening Output Example (D7)

```
Screening Results:
  AN3: 0.6G → 1.0× baseline → Normal
  AN6: 0.5G → 1.0× baseline → Normal
  AN7: 2.1G → 2.3× baseline → ALARM ⚠️
  AN8: 1.8G → 2.3× baseline → ALARM ⚠️
  AN9: 1.5G → 1.7× baseline → Alert
```

---

## Phase 2: Analyze Alarm Sensors

For each sensor flagged as ALARM:

### FFT Analysis
- Find dominant frequency peaks
- Identify harmonic series (1×, 2×, 3× pattern)
- Compare peaks to known GMF frequencies
- Note: peaks near 2,347 Hz → ISS GMF; near 1,900 Hz → IMS GMF

### Envelope Analysis
- Demodulate high-frequency signal
- Compute kurtosis
- Find envelope spectrum peaks at bearing fault frequencies
- Note: kurtosis > 4 = abnormal impulsiveness

### Sideband Analysis
- Look for sidebands around GMF peaks
- Count orders (GMF ± 1×shaft, ± 2×shaft, ...)
- Measure modulation depth
- Note: sidebands at ±ISS shaft rate = ISS gear damage

---

## Phase 3: Specialist Queries

Based on findings, route to specialists:

| Finding | Route To |
|---------|----------|
| GMF peaks + sidebands at ±shaft rate | Gearbox Specialist |
| Kurtosis > 4 + BPFO peaks | Bearing Specialist |
| Frequency questions | Signal Processing Specialist |
| Failure mode mechanism | Knowledge Specialist |

---

## Phase 4: Evidence Synthesis

Collect all findings into numbered evidence items:

```
E001: AN7 RMS = 2.1G (alarm threshold: 1.35G) — significant elevation
E042: GMF peaks at 2,347 Hz (ISS), 4,694 Hz, 7,041 Hz — 3 harmonics confirmed
E047: AN7 envelope kurtosis = 4.2 — moderate impulsiveness
E048: Sidebands at 2,347 ± 30 Hz (1× ISS shaft rate) — modulation confirmed
```

Map evidence to failure mode rules in `knowledge/active/hypothesis_rules.json`.

---

## Phase 5: Report

### Hypothesis Ranking

Score each failure mode based on evidence match:
- Start with prior probability from failure mode base rates
- Add evidence weight for each supporting item
- Subtract for contradicting evidence
- Normalize to 0.0–1.0

### Report Template

```
Investigation: [recording]
Condition: [HEALTHY / DAMAGED]
Risk: [LOW / MEDIUM / HIGH / CRITICAL]

Top Hypothesis: [failure mode] ([confidence])
Evidence: [E-numbers], [E-numbers]...

Alternatives:
  2. [failure mode] ([confidence])
  3. [failure mode] ([confidence])

ISO 20816 Assessment: Zone [A/B/C/D] — [action]
Recommendation: [maintain / inspect / replace / shutdown]
```

---

## FFT Interpretation Guide

| Peak Location | Likely Source | Confirm By |
|---------------|---------------|------------|
| 2,347 Hz | ISS GMF | Check AN7 amplitude; check sidebands |
| 1,900 Hz | IMS GMF | Check AN6 vs AN7; sideband spacing |
| 2,100 Hz | Planetary GMF | Check AN3; planetary shaft sidebands |
| 4.47 Hz (envelope) | HSS BPFO | AN9 kurtosis; BPFO harmonics |
| 5.53 Hz (envelope) | HSS BPFI | AN9; 5.53 ± shaft rate sidebands |
| 0.25 Hz | ISS shaft | Low-frequency; confirm via shaft speed |
| 30 Hz | HSS shaft | Should always be present in raw signal |

---

## Envelope Kurtosis Reference

| Kurtosis | Interpretation | Clinical Stage |
|----------|----------------|----------------|
| 3.0 | Gaussian (healthy) | No impulses |
| 3.5–4.0 | Slightly elevated | Very early damage, monitor |
| 4.0–6.0 | Moderate | Clear damage signal |
| 6.0–8.0 | High | Advanced damage |
| > 8.0 | Very high | Severe/catastrophic |
