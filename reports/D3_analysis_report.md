# Gearbox Vibration Analysis Report

**Recording:** `D3.mat`  
**Condition:** damaged  
**HSS speed:** 1799.9 rpm  
**Duration:** 60.0 s @ 40000 Hz  
**Generated:** 2026-06-11 13:31 UTC  

---

## Executive summary

**Overall health:** DEGRADED — INVESTIGATE  
4 sensor(s) in alarm, 2 in alert. Primary concern: Scuffing @ HS-ST Gear Set.

**Leading hypothesis:** Scuffing on HS-ST Gear Set (confidence: high, score: 0.99)

---

## Sensor screening (RMS vs healthy baseline)

| Sensor | RMS (m/s²) | Baseline | Ratio | Status |
|--------|------------|----------|-------|--------|
| AN3 | 2.8907 | 1.1325 | 2.55× | alarm |
| AN4 | 2.8936 | 1.9151 | 1.51× | alert |
| AN5 | 3.9358 | 1.7228 | 2.28× | alarm |
| AN6 | 4.2006 | 2.8211 | 1.49× | normal |
| AN7 | 3.8898 | 2.6200 | 1.48× | normal |
| AN8 | 7.6531 | 4.7406 | 1.61× | alert |
| AN9 | 7.2201 | 2.0655 | 3.50× | alarm |
| AN10 | 4.0158 | 1.9100 | 2.10× | alarm |

**Alarm sensors:** AN3, AN5, AN9, AN10  
**Alert sensors:** AN4, AN8  

---

## Key evidence

Elevated metrics (alert/alarm) cited in hypotheses:

| ID | Sensor | Metric | Value | Baseline | Status | Notes |
|----|--------|--------|-------|----------|--------|-------|
| E001 | AN3 | rms | 2.8907 | 1.1325 | alarm | ratio=2.55x baseline |
| E002 | AN4 | rms | 2.8936 | 1.9151 | alert | ratio=1.51x baseline |
| E003 | AN5 | rms | 3.9358 | 1.7228 | alarm | ratio=2.28x baseline |
| E006 | AN8 | rms | 7.6531 | 4.7406 | alert | ratio=1.61x baseline |
| E007 | AN9 | rms | 7.2201 | 2.0655 | alarm | ratio=3.50x baseline |
| E008 | AN10 | rms | 4.0158 | 1.9100 | alarm | ratio=2.10x baseline |
| E031 | AN9 | HS-SH-B_BPFI | 0.0754 | 0.0009 | alarm |  |
| E046 | AN6 | ims_gmf_172_5_hz | 0.0311 | 0.0157 | alert |  |
| E047 | AN6 | hss_gmf_660_hz | 0.3542 | 0.1823 | alert |  |
| E051 | AN7 | ser_at_hss_gmf | 7.3181 | 1.8946 | alarm |  |

---

## Failure hypotheses (ranked)

### 1. Scuffing — HS-ST Gear Set

- **Confidence:** high (score 0.99)
- **Failure mode ID:** `scuffing`
- **Evidence:** E051

Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.

**Recommended actions:**
- Inspect lubrication system
- Schedule borescope or teardown of affected stage
- Compare trend to healthy baseline

### 2. Bearing Overheating — HS-SH Downwind Bearings

- **Confidence:** high (score 0.99)
- **Failure mode ID:** `overheating`
- **Evidence:** E031

Thermal damage to bearing from oil loss; physical finding, not directly measured by accelerometers.

**Recommended actions:**
- Verify lubrication
- Inspect HS downwind bearing pair

### 3. Bearing Damage — HS-SH Downwind Bearings

- **Confidence:** high (score 0.99)
- **Failure mode ID:** `bearing_damage`
- **Evidence:** E031

General bearing degradation including raceway and roller damage; early faults often require envelope demodulation.

**Recommended actions:**
- Envelope analysis at bearing-specific bands
- Cross-check multiple sensors on same shaft

### 4. Bearing Dents / Indentations — HS-SH Downwind Bearings

- **Confidence:** high (score 0.99)
- **Failure mode ID:** `dents`
- **Evidence:** E031

Mechanical indentations from assembly or debris; produces impulsive bearing defect signatures.

### 5. Fretting Corrosion — IMS-ST Gear Set

- **Confidence:** medium (score 0.70)
- **Failure mode ID:** `fretting_corrosion`
- **Evidence:** E046

Micro-welding and oxidation at contacting surfaces under low amplitude oscillation; confirmed on IMS gear set, ring/sun, and planet carrier bearing.

**Recommended actions:**
- Monitor trend over multiple recordings
- Inspect planet carrier and ring gear interfaces

### 6. Scuffing — IMS-ST Gear Set

- **Confidence:** medium (score 0.70)
- **Failure mode ID:** `scuffing`
- **Evidence:** E046

Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.

**Recommended actions:**
- Inspect lubrication system
- Schedule borescope or teardown of affected stage
- Compare trend to healthy baseline

### 7. Polishing Wear — IMS-ST Gear Set

- **Confidence:** medium (score 0.70)
- **Failure mode ID:** `polishing_wear`
- **Evidence:** E046

Smooth wear of tooth surfaces; associated with distributed gear wear rather than discrete tooth faults.

**Recommended actions:**
- Oil analysis
- Trend monitoring against healthy baseline

---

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

---

## Full evidence log

| ID | Sensor | Metric | Value | Baseline | Status | Tool |
|----|--------|--------|-------|----------|--------|------|
| E001 | AN3 | rms | 2.8907 | 1.1325 | alarm | baseline_comparison |
| E002 | AN4 | rms | 2.8936 | 1.9151 | alert | baseline_comparison |
| E003 | AN5 | rms | 3.9358 | 1.7228 | alarm | baseline_comparison |
| E004 | AN6 | rms | 4.2006 | 2.8211 | normal | baseline_comparison |
| E005 | AN7 | rms | 3.8898 | 2.6200 | normal | baseline_comparison |
| E006 | AN8 | rms | 7.6531 | 4.7406 | alert | baseline_comparison |
| E007 | AN9 | rms | 7.2201 | 2.0655 | alarm | baseline_comparison |
| E008 | AN10 | rms | 4.0158 | 1.9100 | alarm | baseline_comparison |
| E009 | AN3 | spectral_peak_hz | 1982.4219 | — | not_available | fft |
| E010 | AN3 | spectral_peak_amplitude | 0.5407 | — | not_available | fft |
| E011 | AN3 | total_amplitude_0_20khz | 32.3690 | — | not_available | fft |
| E012 | AN3 | planetary_gmf_36_45_hz_energy | 0.0000 | — | not_available | gear_mesh_frequency |
| E013 | AN3 | planetary_gmf_36_45_hz_peak | 0.0000 | — | not_available | gear_mesh_frequency |
| E014 | AN5 | spectral_peak_hz | 1323.2422 | — | not_available | fft |
| E015 | AN5 | spectral_peak_amplitude | 0.5560 | — | not_available | fft |
| E016 | AN5 | total_amplitude_0_20khz | 47.4680 | — | not_available | fft |
| E017 | AN5 | gmf_energy | 0.0139 | — | not_available | gear_mesh_frequency |
| E018 | AN5 | gmf_peak | 0.0145 | — | not_available | gear_mesh_frequency |
| E019 | AN5 | envelope_band_energy | 27.7184 | — | not_available | envelope_analysis |
| E020 | AN5 | LS-SH-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E021 | AN5 | LS-SH-B_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E022 | AN8 | envelope_band_energy | 32.1214 | — | not_available | envelope_analysis |
| E023 | AN8 | HS-SH-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E024 | AN8 | HS-SH-A_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E025 | AN9 | spectral_peak_hz | 1982.4219 | — | not_available | fft |
| E026 | AN9 | spectral_peak_amplitude | 0.5733 | — | not_available | fft |
| E027 | AN9 | total_amplitude_0_20khz | 118.7563 | — | not_available | fft |
| E028 | AN9 | gmf_energy | 0.3299 | — | not_available | gear_mesh_frequency |
| E029 | AN9 | gmf_peak | 0.1177 | — | not_available | gear_mesh_frequency |
| E030 | AN9 | envelope_band_energy | 35.0861 | — | not_available | envelope_analysis |
| E031 | AN9 | HS-SH-B_BPFI | 0.0754 | 0.0009 | alarm | bearing_frequencies |
| E032 | AN9 | HS-SH-B_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E033 | AN10 | spectral_peak_hz | 1323.2422 | — | not_available | fft |
| E034 | AN10 | spectral_peak_amplitude | 0.5385 | — | not_available | fft |
| E035 | AN10 | total_amplitude_0_20khz | 47.4326 | — | not_available | fft |
| E036 | AN10 | planetary_gmf_36_45_hz_energy | 0.0000 | — | not_available | gear_mesh_frequency |
| E037 | AN10 | planetary_gmf_36_45_hz_peak | 0.0000 | — | not_available | gear_mesh_frequency |
| E038 | AN10 | envelope_band_energy | 1.7129 | — | not_available | envelope_analysis |
| E039 | AN10 | PLC-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E040 | AN3 | planetary_gmf_36_45_hz | 0.0000 | 0.0000 | not_available | band_energy |
| E041 | AN3 | envelope_8_18_khz_energy | 2.7322 | 2.7021 | normal | envelope_analysis |
| E042 | AN4 | planetary_gmf_36_45_hz | 0.0000 | 0.0000 | not_available | band_energy |
| E043 | AN4 | envelope_8_18_khz_energy | 4.8003 | 4.3318 | normal | envelope_analysis |
| E044 | AN5 | 1x_0_37_hz | 0.0000 | 0.0000 | not_available | shaft_frequency |
| E045 | AN5 | 2x_0_74_hz | 0.0000 | 0.0000 | not_available | shaft_frequency |
| E046 | AN6 | ims_gmf_172_5_hz | 0.0311 | 0.0157 | alert | band_energy |
| E047 | AN6 | hss_gmf_660_hz | 0.3542 | 0.1823 | alert | band_energy |
| E048 | AN6 | IMS-SH-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E049 | AN6 | IMS-SH-B_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E050 | AN7 | hss_gmf_660_hz | 0.1405 | 0.1689 | normal | band_energy |
| E051 | AN7 | ser_at_hss_gmf | 7.3181 | 1.8946 | alarm | sideband_analysis |
| E052 | AN10 | planetary_gmf_36_45_hz | 0.0000 | 0.0000 | not_available | band_energy |

---

## Analysis trace

- Deep-dive tools executed: 20
- Evidence items collected: 52
- Hypothesis rules matched: 7

_Phase 1 rule-based report — all conclusions trace to numbered evidence._
