# Gearbox Vibration Analysis Report

**Recording:** `H7.mat`  
**Condition:** healthy  
**HSS speed:** 1800.0 rpm  
**Duration:** 60.0 s @ 40000 Hz  
**Generated:** 2026-06-11 13:32 UTC  

---

## Executive summary

**Overall health:** HEALTHY  
All sensors within healthy RMS baseline thresholds.

**Leading hypothesis:** None matched rule engine criteria.

---

## Sensor screening (RMS vs healthy baseline)

| Sensor | RMS (m/s²) | Baseline | Ratio | Status |
|--------|------------|----------|-------|--------|
| AN3 | 1.1354 | 1.1325 | 1.00× | normal |
| AN4 | 1.9146 | 1.9151 | 1.00× | normal |
| AN5 | 1.7224 | 1.7228 | 1.00× | normal |
| AN6 | 2.8210 | 2.8211 | 1.00× | normal |
| AN7 | 2.6197 | 2.6200 | 1.00× | normal |
| AN8 | 4.7924 | 4.7406 | 1.01× | normal |
| AN9 | 2.0548 | 2.0655 | 0.99× | normal |
| AN10 | 1.9153 | 1.9100 | 1.00× | normal |

**Alarm sensors:** none  
**Alert sensors:** none  

---

## Key evidence

Elevated metrics (alert/alarm) cited in hypotheses:

_No elevated evidence — recording appears within normal limits._

---

## Failure hypotheses (ranked)

_No hypotheses matched. Review raw evidence or adjust thresholds._
---

## Recommended actions (consolidated)

- Continue routine monitoring.

---

## Full evidence log

| ID | Sensor | Metric | Value | Baseline | Status | Tool |
|----|--------|--------|-------|----------|--------|------|
| E001 | AN3 | rms | 1.1354 | 1.1325 | normal | baseline_comparison |
| E002 | AN4 | rms | 1.9146 | 1.9151 | normal | baseline_comparison |
| E003 | AN5 | rms | 1.7224 | 1.7228 | normal | baseline_comparison |
| E004 | AN6 | rms | 2.8210 | 2.8211 | normal | baseline_comparison |
| E005 | AN7 | rms | 2.6197 | 2.6200 | normal | baseline_comparison |
| E006 | AN8 | rms | 4.7924 | 4.7406 | normal | baseline_comparison |
| E007 | AN9 | rms | 2.0548 | 2.0655 | normal | baseline_comparison |
| E008 | AN10 | rms | 1.9153 | 1.9100 | normal | baseline_comparison |
| E009 | AN3 | planetary_gmf_36_45_hz | 0.0000 | 0.0000 | not_available | band_energy |
| E010 | AN3 | envelope_8_18_khz_energy | 2.7275 | 2.7021 | normal | envelope_analysis |
| E011 | AN4 | planetary_gmf_36_45_hz | 0.0000 | 0.0000 | not_available | band_energy |
| E012 | AN4 | envelope_8_18_khz_energy | 4.3768 | 4.3318 | normal | envelope_analysis |
| E013 | AN5 | 1x_0_37_hz | 0.0000 | 0.0000 | not_available | shaft_frequency |
| E014 | AN5 | 2x_0_74_hz | 0.0000 | 0.0000 | not_available | shaft_frequency |
| E015 | AN5 | LS-SH-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E016 | AN5 | LS-SH-B_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E017 | AN6 | ims_gmf_172_5_hz | 0.0153 | 0.0157 | normal | band_energy |
| E018 | AN6 | hss_gmf_660_hz | 0.1810 | 0.1823 | normal | band_energy |
| E019 | AN6 | IMS-SH-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E020 | AN6 | IMS-SH-B_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E021 | AN7 | hss_gmf_660_hz | 0.1705 | 0.1689 | normal | band_energy |
| E022 | AN7 | ser_at_hss_gmf | 1.9737 | 1.8946 | normal | sideband_analysis |
| E023 | AN8 | HS-SH-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E024 | AN8 | HS-SH-A_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E025 | AN9 | HS-SH-B_BPFI | 0.0008 | 0.0009 | normal | bearing_frequencies |
| E026 | AN9 | HS-SH-B_BPFO | 0.0000 | 0.0000 | normal | bearing_frequencies |
| E027 | AN10 | planetary_gmf_36_45_hz | 0.0000 | 0.0000 | not_available | band_energy |
| E028 | AN10 | PLC-A_BPFI | 0.0000 | 0.0000 | normal | bearing_frequencies |

---

## Analysis trace

- Deep-dive tools executed: 0
- Evidence items collected: 28
- Hypothesis rules matched: 0

_Phase 1 rule-based report — all conclusions trace to numbered evidence._
