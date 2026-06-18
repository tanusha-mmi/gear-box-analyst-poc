# Agentic Gearbox Vibration Analysis Report

**Case ID:** `437e7e92-7a63-403e-8679-6b3e8732d3ab`
**Recording:** `D7.mat`
**Planner:** heuristic
**Status:** concluded
**Condition:** damaged
**HSS speed:** 1800.5 rpm
**Duration:** 60.0 s
**Generated:** 2026-06-11 14:35 UTC

---

## Executive summary

**Overall health:** DEGRADED — INVESTIGATE
**Leading hypothesis:** Scuffing on HS-ST Gear Set (confidence: high, score: 0.99)

## Sensor screening

| Sensor | RMS | Baseline | Ratio | Status |
|--------|-----|----------|-------|--------|
| AN3 | 2.8328 | 1.1325 | 2.50× | alarm |
| AN4 | 2.7672 | 1.9151 | 1.44× | normal |
| AN5 | 3.9745 | 1.7228 | 2.31× | alarm |
| AN6 | 4.4127 | 2.8211 | 1.56× | alert |
| AN7 | 3.9950 | 2.6200 | 1.52× | alert |
| AN8 | 7.9766 | 4.7406 | 1.68× | alert |
| AN9 | 7.2308 | 2.0655 | 3.50× | alarm |
| AN10 | 4.0596 | 1.9100 | 2.13× | alarm |

## Key evidence

| ID | Sensor | Metric | Value | Status |
|----|--------|--------|-------|--------|
| E001 | AN3 | rms | 2.8328 | alarm |
| E003 | AN5 | rms | 3.9745 | alarm |
| E004 | AN6 | rms | 4.4127 | alert |
| E005 | AN7 | rms | 3.9950 | alert |
| E006 | AN8 | rms | 7.9766 | alert |
| E007 | AN9 | rms | 7.2308 | alarm |
| E008 | AN10 | rms | 4.0596 | alarm |
| E010 | AN9 | HS-SH-B_BPFI | 0.0742 | alarm |
| E012 | AN7 | ser_at_hss_gmf | 7.5467 | alarm |
| E039 | AN6 | ims_gmf_172_5_hz | 0.0285 | alert |
| E040 | AN6 | hss_gmf_660_hz | 0.3796 | alarm |

## Failure hypotheses (ranked)

### 1. Scuffing — HS-ST Gear Set

- **Confidence:** high (score 0.99)
- **Evidence:** E012
- **Actions:**
  - Inspect lubrication system
  - Schedule borescope or teardown of affected stage
  - Compare trend to healthy baseline

### 2. Bearing Overheating — HS-SH Downwind Bearings

- **Confidence:** high (score 0.99)
- **Evidence:** E010
- **Actions:**
  - Verify lubrication
  - Inspect HS downwind bearing pair

### 3. Bearing Damage — HS-SH Downwind Bearings

- **Confidence:** high (score 0.99)
- **Evidence:** E010
- **Actions:**
  - Envelope analysis at bearing-specific bands
  - Cross-check multiple sensors on same shaft

### 4. Bearing Dents / Indentations — HS-SH Downwind Bearings

- **Confidence:** high (score 0.99)
- **Evidence:** E010

### 5. Fretting Corrosion — IMS-ST Gear Set

- **Confidence:** medium (score 0.72)
- **Evidence:** E039
- **Actions:**
  - Monitor trend over multiple recordings
  - Inspect planet carrier and ring gear interfaces

## Investigation trace (agent actions)

| Step | Tool | Rationale | Result |
|------|------|-----------|--------|
| 1 | `load_recording` | Initialize: load vibration recording | Loaded D7.mat: condition=damaged, hss_rpm=1800.5 |
| 2 | `screen_recording` | First pass: compare RMS to healthy baselines | Screening: 4 alarm, 3 alert sensor(s) |
| 3 | `run_analysis(sensor_id=AN9, tool_id=envelope_analysis)` | HS downwind bearing — highest RMS ratio | Ran envelope_analysis on AN9 |
| 4 | `run_analysis(sensor_id=AN9, tool_id=bearing_frequencies)` | Confirm BPFI/BPFO on AN9 | Ran bearing_frequencies on AN9 |
| 5 | `run_analysis(sensor_id=AN7, tool_id=sideband_analysis)` | HSS SER for scuffing even when AN7 RMS borderline | Ran sideband_analysis on AN7 |
| 6 | `run_analysis(sensor_id=AN8, tool_id=envelope_analysis)` | HS upwind bearing check | Ran envelope_analysis on AN8 |
| 7 | `run_analysis(sensor_id=AN3, tool_id=band_energy)` | Planetary GMF band on ring gear | Ran band_energy on AN3 |
| 8 | `run_analysis(sensor_id=AN10, tool_id=band_energy)` | Planetary carrier GMF | Ran band_energy on AN10 |
| 9 | `run_analysis(sensor_id=AN5, tool_id=fft)` | LS shaft spectral overview | Ran fft on AN5 |
| 10 | `run_analysis(sensor_id=AN3, tool_id=fft)` | Alarm on AN3 — spectral overview | Ran fft on AN3 |
| 11 | `run_analysis(sensor_id=AN9, tool_id=fft)` | Alarm on AN9 — spectral overview | Ran fft on AN9 |
| 12 | `run_analysis(sensor_id=AN10, tool_id=envelope_analysis)` | Bearing sensor AN10 — envelope | Ran envelope_analysis on AN10 |
| 13 | `run_analysis(sensor_id=AN10, tool_id=fft)` | Alarm on AN10 — spectral overview | Ran fft on AN10 |
| 14 | `collect_evidence` | Synthesize numbered evidence from analyses | Collected 47 evidence items |
| 15 | `evaluate_hypotheses` | Score failure hypotheses against rules | Ranked 7 hypotheses; top: Scuffing (0.99) |

## Open questions

- Alarm on AN3, AN5, AN9, AN10 — which stage/component is most likely?

## Investigation notes

- Concluded: hypothesis score threshold met
