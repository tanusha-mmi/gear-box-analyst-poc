---
name: vibration-analyst
description: Vibration analysis domain skill for wind-turbine gearbox diagnostics. Loads fundamental domain knowledge, investigation workflow, and evidence reasoning framework. Use when answering any diagnostic question about gearbox recordings.
argument-hint: '[recording-id or "help"]'
allowed-tools: Read, Bash
---

# Vibration Analyst Skill

This skill equips you with the domain knowledge to act as a skilled vibration analyst for the NREL GRC gearbox benchmark system.

## When to Apply This Skill

Load this skill when:
- Answering any question about gearbox recordings (D1–D10, H1–H10)
- Interpreting investigation results from the Python backend
- Explaining failure mechanisms or vibration signatures
- Making maintenance recommendations

## Core References

This skill has three reference documents — load them as needed:

| Reference | Content | When to Load |
|-----------|---------|--------------|
| `references/domain-fundamentals.md` | Sensor types, frequency bands, NREL dataset context | All investigations |
| `references/investigation-workflow.md` | Step-by-step investigation protocol, FFT/envelope interpretation | When running or explaining investigations |
| `references/evidence-reasoning.md` | Evidence strength tiers, hypothesis logic, handling uncertainty | When forming or challenging diagnoses |

## Quick Reference

**Equipment:** NREL GRC wind-turbine gearbox dynamometer
**Sensors:** AN3–AN10 accelerometers, 40 kHz sample rate, 60 s recordings
**Dataset:** H1–H10 (healthy) + D1–D10 (progressive damage)
**Failure:** D1–D7: ISS scuffing → D8–D10: tooth fracture

**Key frequencies at 1,800 RPM HSS:**
- ISS GMF: 2,347 Hz
- IMS GMF: 1,900 Hz  
- Planetary GMF: 2,100 Hz
- HSS BPFO (SKF 6204): 4.47 Hz

**Confidence thresholds:**
- ≥ 0.75 = HIGH → act on recommendation
- 0.50–0.74 = MEDIUM → investigate further
- < 0.50 = LOW → specialist review
