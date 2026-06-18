# Agentic Gearbox Vibration Analysis Report

**Case ID:** `34658844-5d92-4e89-bfb7-79c16ca9661c`
**Recording:** `D1.mat`
**Planner:** heuristic
**Status:** concluded
**Condition:** damaged
**HSS speed:** 1799.8 rpm
**Duration:** 60.0 s @ 40000 Hz
**Generated:** 2026-06-11 17:33 UTC

---

## Executive summary

**Overall health:** DEGRADED — INVESTIGATE
4 sensor(s) in alarm, 2 in alert. Primary concern: Scuffing @ HS-ST Gear Set.

**Leading hypothesis:** Scuffing on HS-ST Gear Set (confidence: high, score: 0.99)

## Sensor screening (RMS vs healthy baseline)

| Sensor | RMS (m/s²) | Baseline | Ratio | Status |
|--------|------------|----------|-------|--------|
| AN3 | 2.8750 | 1.1325 | 2.54× | alarm |
| AN4 | 2.9146 | 1.9151 | 1.52× | alert |
| AN5 | 3.8586 | 1.7228 | 2.24× | alarm |
| AN6 | 4.0247 | 2.8211 | 1.43× | normal |
| AN7 | 3.7738 | 2.6200 | 1.44× | normal |
| AN8 | 7.5641 | 4.7406 | 1.60× | alert |
| AN9 | 7.1548 | 2.0655 | 3.46× | alarm |
| AN10 | 3.9632 | 1.9100 | 2.07× | alarm |

**Alarm sensors:** AN3, AN5, AN9, AN10  
**Alert sensors:** AN4, AN8  

## Trend analysis (multi-recording)

Compared **10** recordings: D1, D2, D3, D4, D5, D6, D7, D8, D9, D10

| Sensor | First RMS | Last RMS | Drift | vs Baseline | Status | Trend |
|--------|-----------|----------|-------|-------------|--------|-------|
| AN4 | 2.9146 | 2.7143 | 0.93× | 1.42× | stable | mixed |
| AN6 | 4.0247 | 4.4533 | 1.11× | 1.58× | alert | mixed |

- AN6 (IMS) shows upward RMS trend — weak single-file IMS damage may be emerging.

## Key evidence

Elevated metrics (alert/alarm) cited in hypotheses:

| ID | Sensor | Metric | Value | Baseline | Status | Notes |
|----|--------|--------|-------|----------|--------|-------|
| E001 | AN3 | rms | 2.8750 | 1.1325 | alarm | ratio=2.54x baseline |
| E002 | AN4 | rms | 2.9146 | 1.9151 | alert | ratio=1.52x baseline |
| E003 | AN5 | rms | 3.8586 | 1.7228 | alarm | ratio=2.24x baseline |
| E006 | AN8 | rms | 7.5641 | 4.7406 | alert | ratio=1.60x baseline |
| E007 | AN9 | rms | 7.1548 | 2.0655 | alarm | ratio=3.46x baseline |
| E008 | AN10 | rms | 3.9632 | 1.9100 | alarm | ratio=2.07x baseline |
| E010 | AN9 | HS-SH-B_BPFI | 0.0724 | 0.0009 | alarm |  |
| E012 | AN7 | ser_at_hss_gmf | 7.0713 | 1.0000 | alarm |  |
| E041 | AN6 | ims_gmf_172_5_hz | 0.0331 | 0.0157 | alarm |  |
| E042 | AN6 | hss_gmf_660_hz | 0.3394 | 0.1823 | alert |  |

## Failure hypotheses (ranked)

### 1. Scuffing — HS-ST Gear Set

- **Confidence:** high (score 0.99)
- **Failure mode ID:** `scuffing`
- **Evidence:** E012

Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.

**Recommended actions:**
- Inspect lubrication system
- Schedule borescope or teardown of affected stage
- Compare trend to healthy baseline

### 2. Bearing Overheating — HS-SH Downwind Bearings

- **Confidence:** high (score 0.99)
- **Failure mode ID:** `overheating`
- **Evidence:** E010

Thermal damage to bearing from oil loss; physical finding, not directly measured by accelerometers.

**Recommended actions:**
- Verify lubrication
- Inspect HS downwind bearing pair

### 3. Bearing Damage — HS-SH Downwind Bearings

- **Confidence:** high (score 0.99)
- **Failure mode ID:** `bearing_damage`
- **Evidence:** E010

General bearing degradation including raceway and roller damage; early faults often require envelope demodulation.

**Recommended actions:**
- Envelope analysis at bearing-specific bands
- Cross-check multiple sensors on same shaft

### 4. Bearing Dents / Indentations — HS-SH Downwind Bearings

- **Confidence:** high (score 0.99)
- **Failure mode ID:** `dents`
- **Evidence:** E010

Mechanical indentations from assembly or debris; produces impulsive bearing defect signatures.

### 5. Fretting Corrosion — IMS-ST Gear Set

- **Confidence:** medium (score 0.70)
- **Failure mode ID:** `fretting_corrosion`
- **Evidence:** E041

Micro-welding and oxidation at contacting surfaces under low amplitude oscillation; confirmed on IMS gear set, ring/sun, and planet carrier bearing.

**Recommended actions:**
- Monitor trend over multiple recordings
- Inspect planet carrier and ring gear interfaces

## Knowledge provenance

Bibliography entries linked to ranked failure hypotheses:

- **NREL Gearbox Reliability Collaborative (GRC) Benchmark Datasets** (2011)
- **Gearbox Reliability Collaborative Failure Analysis Report** (`NREL/SR-5000-53062`) (2011)
- **Gearbox Analyst POC — Hypothesis Rule Engineering** (2024)
- **NREL GRC Vibration Analysis Round Robin** (2013)

## Diagnostic disambiguation

- Gear and bearing failure modes both rank highly — dual pathology is plausible on this benchmark gearbox (oil starvation history).
- Gear indicators: GMF and sidebands at stage mesh frequency
- Bearing indicators: BPFO/BPFI in envelope spectrum, non-synchronous to GMF
- Bearing envelope evidence (E010) supports bearing-related hypotheses.
- SER evidence (E012) supports gear mesh / scuffing hypotheses.

## Recommended actions (consolidated)

- Inspect lubrication system
- Schedule borescope or teardown of affected stage
- Compare trend to healthy baseline
- Verify lubrication
- Inspect HS downwind bearing pair
- Envelope analysis at bearing-specific bands
- Cross-check multiple sensors on same shaft
- Monitor trend over multiple recordings
- Inspect planet carrier and ring gear interfaces
- Oil analysis
- Trend monitoring against healthy baseline

## Investigation trace (agent actions)

| Step | Tool | Rationale | Result |
|------|------|-----------|--------|
| 1 | `load_recording` | Initialize: load vibration recording | Loaded D1.mat: condition=damaged, hss_rpm=1799.8 |
| 2 | `screen_recording` | First pass: compare RMS to healthy baselines | Screening: 4 alarm, 2 alert sensor(s) |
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
| 14 | `compare_trend(sensor_ids=['AN4', 'AN6'])` | AN6 normal on damaged gearbox — compare RMS trend across sib | Trend across 10 recordings; rising: AN6; alert: AN |
| 15 | `run_analysis(sensor_id=AN6, tool_id=band_energy)` | AN6 rising trend — IMS GMF band check | Ran band_energy on AN6 |
| 16 | `query_knowledge(query=damage_guidance, stage_id=intermediate_speed_stage)` | AN6 normal — IMS damage may be weak in vibration (NREL note) | Knowledge query: damage_guidance |
| 17 | `collect_evidence` | Synthesize numbered evidence from analyses | Collected 49 evidence items |
| 18 | `evaluate_hypotheses` | Score failure hypotheses against rules | Ranked 7 hypotheses; top: Scuffing (0.99) |

## Open questions

- Alarm on AN3, AN5, AN9, AN10 — which stage/component is most likely?
- Rising RMS trend on AN6 across recordings — confirm with band/GMF analysis?

## Investigation notes

- AN6 (IMS) shows upward RMS trend — weak single-file IMS damage may be emerging.
- Concluded: hypothesis score threshold met

---

_Agentic report — conclusions trace to numbered evidence and investigation steps._
