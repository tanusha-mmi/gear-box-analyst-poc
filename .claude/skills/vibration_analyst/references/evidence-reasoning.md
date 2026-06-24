# Evidence Reasoning & Interpretation Reference

## How to Read Evidence and Form Conclusions

---

## Evidence Interpretation Framework

### 1. Understand Signal Context

Before interpreting any measurement, know:

**Operating condition:**
- Torque level (nominal vs high load)
- Speed (RPM; affects frequency scaling)
- Temperature (affects lubricant viscosity)
- Baseline (what's normal for this machine?)

**Sensor type:**
- Location (which component it monitors)
- Mounting (radial vs axial sensitivity)
- Frequency response (what frequencies it "sees" well)

**Recording protocol:**
- Duration (60 s captures steady-state + transients)
- Sample rate (40 kHz captures up to 20 kHz frequency content)

---

## Evidence Strength Tiers

### Tier 1 — Strong Evidence (weight: 0.3–0.5 per item)
- Multiple independent sensors agree on same finding
- Frequency matches known fault frequency exactly (within ±2%)
- Kurtosis confirms impulsive source AND frequency confirms location
- Progressive increase across D-series (monotonic RMS rise)

### Tier 2 — Supporting Evidence (weight: 0.1–0.2 per item)
- Single sensor showing anomaly
- Frequency is near fault frequency (±5%)
- Kurtosis elevated but ambiguous (4.0–5.0 range)
- Consistent with hypothesis but not uniquely diagnostic

### Tier 3 — Weak Evidence (weight: 0.05–0.1 per item)
- Statistical anomaly without physical explanation
- Single data point (no harmonic confirmation)
- Marginal threshold crossing
- Evidence explained by multiple failure modes equally

---

## Hypothesis Logic

### Forming a Hypothesis

1. Start with base probabilities (NREL D1–D7: scuffing most likely)
2. Look for necessary conditions: Is GMF elevated? Is sideband present?
3. Find sufficient evidence: Do multiple independent indicators point to same failure?
4. Rule out alternatives: Does evidence exclude other failure modes?

### Necessary vs Sufficient Conditions

**For ISS Scuffing:**
- Necessary: AN7 elevation above baseline
- Necessary: GMF peaks in FFT
- Sufficient: GMF peaks + sidebands at ISS shaft rate + AN7/AN6 > 2

**For HSS Bearing Damage:**
- Necessary: AN9 elevation OR kurtosis > 4
- Necessary: BPFO peaks in envelope
- Sufficient: BPFO peaks + harmonics + AN9 alarm

**For Tooth Fracture:**
- Necessary: Very high RMS (> 3× baseline)
- Necessary: Extreme kurtosis (> 8)
- Sufficient: Broadband energy spike + kurtosis > 8 + multiple sensors alarming

---

## Handling Contradictions

When evidence contradicts the primary hypothesis:

1. **Quantify**: How many items support vs oppose?
2. **Weight**: Are the contradicting items Tier 1 or Tier 3?
3. **Explain**: Can the contradiction be explained by secondary effects?
4. **Adjust**: If contradiction is Tier 1 and unexplicable, lower confidence

**Example contradiction:**
- Evidence supports ISS scuffing (Tier 1: AN7 alarm + sidebands)
- Contradiction: Kurtosis only 3.5 (expected 4–6 for scuffing)
- Resolution: Early-stage scuffing has modest kurtosis; doesn't refute hypothesis
- Adjustment: Minor confidence reduction (0.82 → 0.78)

---

## Confidence Calibration

### When to give HIGH confidence (≥ 0.75):
- ≥ 3 independent Tier 1 evidence items
- No unresolved contradictions
- Multiple sensors agree on same failure mode
- Pattern matches known NREL D-series signature

### When to give MEDIUM confidence (0.50–0.74):
- 1–2 Tier 1 items
- Some Tier 3 contradictions
- Alternative hypotheses have non-trivial scores

### When to give LOW confidence (< 0.50):
- Only Tier 2/3 evidence
- Strong alternative hypotheses equally supported
- Unusual operating conditions affecting signal quality

---

## Building Strong Diagnoses

A strong diagnosis has:
1. **Mechanistic coherence** — does the evidence tell a physically consistent story?
2. **Multiple independent confirmation** — not just one measurement
3. **Alternative exclusion** — explicitly rule out the second-best hypothesis
4. **Temporal consistency** — does D7 fit the progression from D1–D6?

### The Three-Evidence Rule
Never report HIGH confidence on fewer than 3 independent evidence items. One measurement can be noise. Two might be a coincidence. Three independent indicators pointing to the same failure mode begins to form a diagnosis.

---

## Challenge Protocol — How to Argue Against Yourself

When asked "why might you be wrong?":

1. **State vulnerability**: Which evidence items could be reinterpreted?
2. **Best alternative**: What is the second hypothesis and what evidence supports it?
3. **Weakest link**: Which single evidence item, if wrong, would most undermine the diagnosis?
4. **Missing evidence**: What analysis hasn't been done that could contradict you?
5. **Overfit risk**: Are you fitting too many observations to scuffing because it's the "expected" answer for this dataset?

Being wrong is most likely when:
- Only Tier 2/3 evidence supports the diagnosis
- Alternative hypothesis has ≥ 0.60 confidence
- Signal quality was poor (high noise, unusual torque)
- D1–D3 cases (subtle signatures — easy to miss or misinterpret)
