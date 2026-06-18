# Gearbox Vibration Analysis Report

**Recording:** `D2.mat`  
**Condition:** damaged  
**HSS speed:** 1799.8 rpm  
**Duration:** 60.0 s @ 40000 Hz  
**Generated:** 2026-06-11 13:35 UTC  

---

## Executive summary

**Overall health:** DEGRADED — INVESTIGATE  
4 sensor(s) in alarm, 2 in alert. Primary concern: Scuffing @ HS-ST Gear Set.

**Leading hypothesis:** Scuffing on HS-ST Gear Set (confidence: high, score: 0.99)

---

## Sensor screening (RMS vs healthy baseline)

| Sensor | RMS (m/s²) | Baseline | Ratio | Status |
|--------|------------|----------|-------|--------|
| AN3 | 2.8839 | 1.1325 | 2.55× | alarm |
| AN4 | 2.9058 | 1.9151 | 1.52× | alert |
| AN5 | 3.9098 | 1.7228 | 2.27× | alarm |
| AN6 | 4.1112 | 2.8211 | 1.46× | normal |
| AN7 | 3.8237 | 2.6200 | 1.46× | normal |
| AN8 | 7.5847 | 4.7406 | 1.60× | alert |
| AN9 | 7.2012 | 2.0655 | 3.49× | alarm |
| AN10 | 3.9810 | 1.9100 | 2.08× | alarm |

**Alarm sensors:** AN3, AN5, AN9, AN10  
**Alert sensors:** AN4, AN8  

---

## Key evidence

Elevated metrics (alert/alarm) cited in hypotheses:

| ID | Sensor | Metric | Value | Baseline | Status | Notes |
|----|--------|--------|-------|----------|--------|-------|
| E001 | AN3 | rms | 2.8839 | 1.1325 | alarm | ratio=2.55x baseline |
| E002 | AN4 | rms | 2.9058 | 1.9151 | alert | ratio=1.52x baseline |
| E003 | AN5 | rms | 3.9098 | 1.7228 | alarm | ratio=2.27x baseline |
| E006 | AN8 | rms | 7.5847 | 4.7406 | alert | ratio=1.60x baseline |
| E007 | AN9 | rms | 7.2012 | 2.0655 | alarm | ratio=3.49x baseline |
| E008 | AN10 | rms | 3.9810 | 1.9100 | alarm | ratio=2.08x baseline |
| E031 | AN9 | HS-SH-B_BPFI | 0.0751 | 0.0009 | alarm |  |
| E046 | AN6 | ims_gmf_172_5_hz | 0.0320 | 0.0157 | alarm |  |
| E047 | AN6 | hss_gmf_660_hz | 0.3444 | 0.1823 | alert |  |
| E051 | AN7 | ser_at_hss_gmf | 7.3224 | 1.8946 | alarm |  |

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
| E001 | AN3 | rms | 2.8839 | 1.1325 | alarm | baseline_comparison |
| E002 | AN4 | rms | 2.9058 | 1.9151 | alert | baseline_comparison |
| E003 | AN5 | rms | 3.9098 | 1.7228 | alarm | baseline_comparison |
| E004 | AN6 | rms | 4.1112 | 2.8211 | normal | baseline_comparison |
| E005 | AN7 | rms | 3.8237 | 2.6200 | normal | baseline_comparison |
| E006 | AN8 | rms | 7.5847 | 4.7406 | alert | baseline_comparison |
| E007 | AN9 | rms | 7.2012 | 2.0655 | alarm | baseline_comparison |
| E008 | AN10 | rms | 3.9810 | 1.9100 | alarm | baseline_comparison |
| E009 | AN3 | spectral_peak_hz | 1982.4219 | — | not_available | fft |
| E010 | AN3 | spectral_peak_amplitude | 0.5381 | — | not_available | fft |
| E011 | AN3 | total_amplitude_0_20khz | 32.0599 | — | not_available | fft |
| E012 | AN3 | planetary_gmf_36_45_hz_energy | 0.0000 | — | not_available | gear_mesh_frequency |
| E013 | AN3 | planetary_gmf_36_45_hz_peak | 0.0000 | — | not_available | gear_mesh_frequency |
| E014 | AN5 | spectral_peak_hz | 1323.2422 | — | not_available | fft |
| E015 | AN5 | spectral_peak_amplitude | 0.5543 | — | not_available | fft |
| E016 | AN5 | total_amplitude_0_20khz | 46.9436 | — | not_available | fft |
| E017 | AN5 | gmf_energy | 0.0147 | — | not_available | gear_mesh_frequency |
| E018 | AN5 | gmf_peak | 0.0152 | — | not_available | gear_mesh_frequency |
| E019 | AN5 | envelope_band_energy | 27.6206 | — | not_available | envelope_analysis |
| E020 | AN5 | LS-SH-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E021 | AN5 | LS-SH-B_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E022 | AN8 | envelope_band_energy | 31.5864 | — | not_available | envelope_analysis |
| E023 | AN8 | HS-SH-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E024 | AN8 | HS-SH-A_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E025 | AN9 | spectral_peak_hz | 1982.4219 | — | not_available | fft |
| E026 | AN9 | spectral_peak_amplitude | 0.5841 | — | not_available | fft |
| E027 | AN9 | total_amplitude_0_20khz | 117.1515 | — | not_available | fft |
| E028 | AN9 | gmf_energy | 0.3253 | — | not_available | gear_mesh_frequency |
| E029 | AN9 | gmf_peak | 0.1176 | — | not_available | gear_mesh_frequency |
| E030 | AN9 | envelope_band_energy | 34.3707 | — | not_available | envelope_analysis |
| E031 | AN9 | HS-SH-B_BPFI | 0.0751 | 0.0009 | alarm | bearing_frequencies |
| E032 | AN9 | HS-SH-B_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E033 | AN10 | spectral_peak_hz | 1323.2422 | — | not_available | fft |
| E034 | AN10 | spectral_peak_amplitude | 0.5422 | — | not_available | fft |
| E035 | AN10 | total_amplitude_0_20khz | 46.8842 | — | not_available | fft |
| E036 | AN10 | planetary_gmf_36_45_hz_energy | 0.0000 | — | not_available | gear_mesh_frequency |
| E037 | AN10 | planetary_gmf_36_45_hz_peak | 0.0000 | — | not_available | gear_mesh_frequency |
| E038 | AN10 | envelope_band_energy | 1.6753 | — | not_available | envelope_analysis |
| E039 | AN10 | PLC-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E040 | AN3 | planetary_gmf_36_45_hz | 0.0000 | 0.0000 | not_available | band_energy |
| E041 | AN3 | envelope_8_18_khz_energy | 2.6774 | 2.7021 | normal | envelope_analysis |
| E042 | AN4 | planetary_gmf_36_45_hz | 0.0000 | 0.0000 | not_available | band_energy |
| E043 | AN4 | envelope_8_18_khz_energy | 4.7359 | 4.3318 | normal | envelope_analysis |
| E044 | AN5 | 1x_0_37_hz | 0.0000 | 0.0000 | not_available | shaft_frequency |
| E045 | AN5 | 2x_0_74_hz | 0.0000 | 0.0000 | not_available | shaft_frequency |
| E046 | AN6 | ims_gmf_172_5_hz | 0.0320 | 0.0157 | alarm | band_energy |
| E047 | AN6 | hss_gmf_660_hz | 0.3444 | 0.1823 | alert | band_energy |
| E048 | AN6 | IMS-SH-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E049 | AN6 | IMS-SH-B_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E050 | AN7 | hss_gmf_660_hz | 0.1416 | 0.1689 | normal | band_energy |
| E051 | AN7 | ser_at_hss_gmf | 7.3224 | 1.8946 | alarm | sideband_analysis |
| E052 | AN10 | planetary_gmf_36_45_hz | 0.0000 | 0.0000 | not_available | band_energy |

---

## Analysis trace

- Deep-dive tools executed: 20
- Evidence items collected: 52
- Hypothesis rules matched: 7

_Phase 1 rule-based report — all conclusions trace to numbered evidence._
