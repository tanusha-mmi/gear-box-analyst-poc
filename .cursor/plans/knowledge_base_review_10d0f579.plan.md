---
name: Knowledge Base Review
overview: "Critical domain review of the NREL GRC gearbox knowledge base against professional vibration analysis requirements. The foundation is sound for a POC scaffold, but the system is not analyst-ready: empty failure ontology, incorrect planetary kinematics, no baselines, and no bearing defect frequencies would cause false or missed diagnoses in production."
todos:
  - id: fix-kinematics
    content: Fix planetary GMF (36.45 Hz), add full NREL Table 3.1 shaft/GMF/tooth frequencies at 1200+1800 rpm
    status: pending
  - id: populate-failures
    content: "Populate gear_failures.json with full ontology: indicators, methods, sensors, progression, actions"
    status: pending
  - id: bearing-freqs
    content: Extend bearing_catalog.json with BPFO/BPFI/BSF/FTF and sensor→bearing mapping + envelope bands
    status: pending
  - id: baselines
    content: Create baselines.json from healthy NREL .mat files (RMS, kurtosis, spectral band energies)
    status: pending
  - id: unify-registry
    content: Resolve AN5/power-flow conflicts; create canonical component_registry.json with cross-file IDs
    status: pending
  - id: planner-rules
    content: Add analysis_tool_catalog.json + hypothesis_rules.json for planner/evidence/confidence scoring
    status: pending
isProject: false
---

# Knowledge Base Critical Review — NREL GRC Gearbox Analyst POC

## Executive Verdict

The knowledge base is a **well-intentioned POC scaffold**, not an industry-grade analyst knowledge layer. Roughly **40% of required analyst knowledge exists** (asset identity, sensor map, gear teeth, teardown history). The remaining **60%** — failure signatures, frequency targets, baselines, tool parameters, and cross-linked reasoning — is missing or incorrect.

A professional analyst using this system today would **miss bearing faults on IMS**, **search the wrong planetary GMF (7.73 Hz vs 36.45 Hz)**, and have **no structured way to distinguish scuffing from polishing wear** beyond generic stage lists.

---

## 1. Domain Accuracy Review

### Strengths

| Area | Assessment |
|------|------------|
| **Gear train geometry** | Tooth counts, stage ratios, helix angles, and overall ratio 81.49 match [NREL benchmarking dataset PDF](https://data.openei.org/files/738/Vibration%20Condition%20Monitoring%20Benchmarking%20Datasets.pdf) Table 1. |
| **Sensor inventory** | AN3–AN10 labels, models (IMI 626B02 / 622B01), units (m/s²), and mounting descriptions align with NREL Table 3. |
| **Teardown history** | [`gearbox_damage_history.json`](knowledge/gearbox_damage_history.json) matches NREL Round Robin Table 2.5 (HSS scuffing, IMS fretting/scuffing/polishing, ring/sun damage, bearing overheating/dents/assembly damage). |
| **Bearing part numbers** | [`bearing_catalog.json`](knowledge/bearing_catalog.json) matches NREL Table 2.2 nomenclature (PLC-A/B, LS-SH-A/B/C, IMS-SH-A/B/C, HS-SH-A/B/C). |
| **Provenance tagging** | `confidence_definitions` in [`sensor_locations.json`](knowledge/sensor_locations.json) and per-field confidence labels are excellent practice for an AI system. |
| **Multi-sensor reasoning** | [`gearbox_structure.json`](knowledge/gearbox_structure.json) `reasoning_rules` (e.g., planetary requires 2-sensor agreement) reflects real analyst cross-validation. |

### Weaknesses and Errors

**Critical engineering error — planetary GMF**

[`gearbox_kinematics.json`](knowledge/gearbox_kinematics.json) lists planetary `estimated_gmf_hz: 7.73`. This is **carrier_freq × sun_teeth (0.368 × 21)**, not gear mesh frequency.

Per NREL Round Robin Table 3.1 at 1800 rpm generator speed:

- Planet→Ring / Sun→Planet mesh: **36.45 Hz** (not 7.73)
- Sun shaft→Intermediate mesh: **172.50 Hz** (file has 173.4 — acceptable)
- Intermediate→HSS mesh: **660.00 Hz** (correct)

**Missing planetary physics** — not documented anywhere:

- 3 planet gears, carrier input, annulus fixed to housing, floating sun (hollow LSS spline)
- Multiple simultaneous GMFs in planetary stage
- Planet rotation frequencies (0.87–1.30 Hz), sun shaft (2.10 Hz), carrier (0.37 Hz)
- Planet pass frequency, ring gear tooth fault frequency (0.74–1.10 Hz)

**Cross-file inconsistencies** (will break planner/evidence engine):

```mermaid
flowchart LR
  subgraph conflict [AN5 Stage Mapping Conflict]
    SL["sensor_locations.json\nLow-Speed Shaft"]
    GS["gearbox_structure.json\nlow_speed_shaft"]
    GK["gearbox_kinematics.json\nplanetary_stage"]
  end
  SL --> GS
  SL -.->|contradicts| GK
```

- **AN5**: [`sensor_locations.json`](knowledge/sensor_locations.json) → Low-Speed Shaft; [`gearbox_structure.json`](knowledge/gearbox_structure.json) → `low_speed_shaft` (not a defined stage key); [`gearbox_kinematics.json`](knowledge/gearbox_kinematics.json) → `planetary_stage`. NREL documents AN5 as **LSS radial** — it monitors the hollow low-speed shaft region influenced by planetary stage, not the ring gear directly.
- **Power flow**: [`gearbox_structure.json`](knowledge/gearbox_structure.json) planetary output = "Low-Speed Shaft"; [`gearbox_kinematics.json`](knowledge/gearbox_kinematics.json) planetary output = "Intermediate-Speed Stage". NREL: carrier = rotor, sun output drives parallel stages via hollow LSS spline.
- **Stage naming**: "Low-Speed Stage" (AN5 in sensors) vs "Low-Speed Planetary Stage" (AN3/4/10) — ambiguous for automated reasoning.
- **Duplicate schemas**: Four files repeat stages, sensors, ratios, and failure lists without a single canonical ID graph.

**Bearing catalog incomplete for diagnostics**

[`bearing_catalog.json`](knowledge/bearing_catalog.json) has part numbers only. Missing:

- BPFO, BPFI, BSF, FTF per bearing at rated speed(s)
- Mapping: HS-SH-B/C → AN9 (downwind), HS-SH-A → AN8 (upwind) — not encoded
- IMS bearing faults are **detectable on AN6** per NREL Round Robin, but AN6 is mapped only to gear/IMS shaft, not bearing monitoring

**Unrealistic / aspirational entries**

- `Surface Fatigue` listed in multiple files but **not in actual teardown** — fine as hypothetical, but must be labeled aspirational
- `related_failures` on sensors (e.g., "Overheating" on accelerometers) conflate **physical damage modes** with **vibration-observable signatures** — overheating is not directly measured by accelerometers
- `Assembly Damage` in damage history has no vibration indicator mapping

---

## 2. Vibration Analysis Readiness

| Technique | Status | Gap |
|-----------|--------|-----|
| **RMS Analysis** | Partially Supported | Operating conditions known; **no healthy baselines**, no per-sensor alarm thresholds, no load/speed normalization rules |
| **Kurtosis Analysis** | Partially Supported | Flagged available; NREL notes kurtosis **fails for early bearing faults** — no guidance on when to distrust it |
| **FFT Analysis** | Partially Supported | Fs=40 kHz, Nyquist OK; **wrong planetary GMF**; no FFT line resolution, window, or averaging spec |
| **Peak Detection** | Partially Supported | No canonical frequency target list per sensor/stage; no tolerance bands (±% of GMF) |
| **Band Energy Analysis** | Partially Supported | No band definitions (e.g., GMF ± N sidebands, 8–18 kHz planetary envelope band per NREL Ch.6) |
| **Gear Mesh Frequency** | Partially Supported | HS and IMS approximately correct; **planetary wrong**; no harmonics (2×, 3× GMF) or per-gear tooth fault freqs |
| **Sideband Analysis** | Missing Required Information | `sideband_analysis: true` but no sideband spacing rules (HSS 30 Hz, IMS 7.5 Hz, sun 2.1 Hz, carrier 0.37 Hz); no SER/FM0/Sideband Index definitions from NREL Table 4.1 |
| **Envelope Analysis** | Missing Required Information | Explicitly `envelope_analysis: false`; no demodulation bands, no resonance carrier frequencies per sensor |
| **Bearing Frequency Analysis** | Missing Required Information | No defect frequencies; NREL Table 3.2 has full bearing freq tables at 1800/1200 rpm — not imported |

---

## 3. Failure Coverage Review

[`gear_failures.json`](knowledge/gear_failures.json) is **empty** — this alone blocks the Failure Knowledge Engine in [`SYSTEM_DESIGN.md`](SYSTEM_DESIGN.md).

| Failure Mode | Coverage | Notes |
|--------------|----------|-------|
| **Scuffing** | Partial | In teardown + stage lists; no vibration signature (GMF harmonics, elevated SER, sidebands) |
| **Fretting Corrosion** | Partial | Teardown confirmed; no spectral/time-domain indicators |
| **Polishing Wear** | Partial | Listed; NREL associates with distributed wear — needs trend/baseline logic, not peak detection alone |
| **Surface Fatigue** | Missing | Named but no description, progression, or indicators; not in teardown |
| **Gear Wear** | Partial | Generic label only |
| **Gear Damage** | Partial | Fragmented labels ("Tooth Damage", "IMS Gear Damage") — not unified ontology |
| **Misalignment** | Missing | AN5 purpose mentions it; no failure entry, no 2× shaft order rules, no axial data (NREL has AN2 axial on main bearing — out of POC scope) |
| **Looseness** | Missing | Not referenced anywhere |
| **Imbalance** | Missing | AN5 purpose only; no 1× rules |
| **Bearing Damage** | Partial | Teardown has overheating/dents/assembly; no BPFO/BPFI symptom mapping, no envelope workflow |

**Missing from NREL damage table but vibration-relevant**: Sun Pinion Thrust Rings fretting, LSS Seal Plate scuffing, planet carrier upwind bearing fretting — partially in `known_fault_locations` but not linked to sensors or methods.

**Missing diagnostic disambiguation**: Scuffing vs polishing vs fretting share overlapping spectral effects; no rules to separate them.

---

## 4. Planner Readiness Review

Architecture from [`SYSTEM_DESIGN.md`](SYSTEM_DESIGN.md):

```mermaid
flowchart TD
  Signal --> Screening
  Screening --> Planner
  Planner --> Tools
  Tools --> Evidence
  Evidence --> Reasoning
  Reasoning --> Report
```

| Planner Need | Present? | Gap |
|--------------|----------|-----|
| **Intelligent analysis planning** | Weak | Generic `reasoning_priority` lists (same 5 methods per stage); no screening triggers (RMS > X → FFT) |
| **Tool selection** | Weak | `failure_analysis_mapping` covers only 4 failures; `available_analysis_methods` is boolean flags, not invocable tool specs |
| **Hypothesis generation** | Weak | `reasoning_guidance` in damage history is stage→failure lists only; no symptom→hypothesis graph |
| **Evidence collection** | Missing | No evidence schema (metric, sensor, frequency, baseline_delta, confidence_weight) |
| **Confidence scoring** | Missing | Sensor agreement rules exist; no rubric for evidence strength, no false-alarm guards (NREL FirstCheck / sensor validation) |

**What a planner cannot do today**:

- Decide "run envelope on AN6 BPFI band for ISS downwind bearing" — frequencies and bands absent
- Decide "use TSA + SER on AN7 for HSS scuffing" — SER not defined
- Choose 1200 vs 1800 rpm frequency set — only 1800 rpm partially encoded
- Resolve AN5 stage ambiguity — conflicting mappings

---

## 5. Production Readiness Review

### Missing Files (vs [`KNOWLEDGE_REQUIREMENTS.md`](KNOWLEDGE_REQUIREMENTS.md))

| Required | Status |
|----------|--------|
| [`gear_failures.json`](knowledge/gear_failures.json) | **Empty** |
| Baseline knowledge (healthy stats, feature distributions) | **Does not exist** |
| `analysis_tool_catalog.json` (FFT params, envelope bands, TSA settings) | **Missing** |
| `frequency_reference.json` (NREL Table 3.1 + 3.2 at 1200/1800 rpm) | **Missing** (partial stub in kinematics) |
| `hypothesis_rules.json` or reasoning graph | **Missing** |
| `evidence_schema.json` | **Missing** |
| JSON Schema / validation | **Missing** |

### Missing Metadata and Relationships

- Unified component IDs linking: gear element ↔ shaft ↔ bearing catalog ID ↔ sensor ↔ failure mode ↔ analysis method
- Operating condition matrix (Case A/B/C from NREL — different load/speed combos affect detectability)
- Test metadata linkage (healthy vs damaged gearbox, dynamometer vs field)
- Sensor sensitivity / structural path (why AN6 sees IMS bearings but isn't tagged for bearing monitoring)

### Missing Physics

- Full kinematic model (all shaft speeds as function of generator RPM)
- Planetary kinematics (3-planet, fixed ring, floating sun)
- Modulation model (which shaft modulates which GMF sidebands)
- Gear diagnostic features: SER, FM0, Sideband Index, SIL (NREL Table 4.1)
- Order tracking / synchronous resampling guidance (critical for wind — NREL Ch.3)

---

## Deliverable Summary

### Strengths

1. Correct NREL asset identity, gear teeth, ratios, and sensor hardware map
2. Verified teardown damage aligned with benchmark ground truth
3. Confidence/provenance labeling is production-quality thinking
4. Multi-sensor agreement rules for planetary and HSS stages
5. Operating test conditions (40 kHz, 1800 rpm, 50% power) documented
6. Clear architecture vision in design docs

### Weaknesses

1. **Empty failure knowledge file** — core engine has nothing to reason with
2. **Incorrect planetary GMF** — would cause systematic false negatives
3. **No baseline data** — cannot perform stated core workflow (compare to healthy)
4. **Bearing catalog is parts list only** — envelope/BPFI workflow impossible
5. **Cross-file contradictions** (AN5, power flow, stage names)
6. **Envelope and bearing analysis explicitly disabled** despite bearing damage being primary POC scenario
7. **Duplicate, unlinked JSON** — maintenance and hallucination risk for LLM phase
8. **No analysis tool parameters** — planner cannot invoke tools deterministically

### Missing Knowledge (Highest Impact)

1. Structured failure ontology (symptoms, indicators, progression, actions) per [`KNOWLEDGE_REQUIREMENTS.md`](KNOWLEDGE_REQUIREMENTS.md)
2. NREL Table 3.1 shaft + GMF + tooth fault frequencies (1200 and 1800 rpm)
3. NREL Table 3.2 bearing defect frequencies with sensor→bearing mapping
4. Healthy baseline feature statistics per sensor (from healthy gearbox dataset)
5. Sideband/envelope/SER diagnostic rules from NREL Round Robin Ch.3–6
6. Planetary stage physics (configuration, multiple GMFs, planet count)
7. Hypothesis disambiguation and confidence scoring rubric

---

## Priority Improvements

### High Priority (blocks credible analyst output)

1. **Populate [`gear_failures.json`](knowledge/gear_failures.json)** with full ontology: description, causes, vibration indicators, affected components, recommended analyses, sensor expectations, progression, actions — for all teardown-confirmed modes minimum
2. **Fix [`gearbox_kinematics.json`](knowledge/gearbox_kinematics.json) `derived_kinematics`**: replace 7.73 Hz with 36.45 Hz planetary mesh; add all shaft frequencies and GMF harmonics from NREL Table 3.1; add 1200 rpm column
3. **Extend [`bearing_catalog.json`](knowledge/bearing_catalog.json)**: computed BPFO/BPFI/BSF/FTF at 1800 and 1200 rpm; map each bearing ID to monitored sensor(s) and envelope band recommendations
4. **Create `baselines.json`** (or per-sensor baseline stats from healthy .mat files): RMS, kurtosis, crest factor, band energy at key frequencies
5. **Resolve AN5 and power-flow inconsistencies** across all files; establish single canonical `component_registry.json`
6. **Enable envelope/bearing analysis** in knowledge with explicit tool parameters

### Medium Priority (improves diagnosis quality)

1. Add `analysis_tool_catalog.json` — FFT window, lines, peak tolerance, envelope bandpass per fault class
2. Import gear diagnostic features (SER, FM0, Sideband Index) with thresholds
3. Add hypothesis rules: evidence patterns → failure ranking with disambiguation (scuffing vs polishing)
4. Add operating case matrix (NREL Cases A/B/C) and detectability notes
5. Link IMS/HS bearing faults to AN6/AN8/AN9 with cross-sensor validation rules
6. Add misalignment, imbalance, looseness as secondary hypotheses with 1×/2× shaft order logic
7. JSON Schema validation for all knowledge files

### Low Priority (polish and scale)

1. Deduplicate stage/sensor data — reference by ID instead of copy-paste across files
2. Add sensor validation / FirstCheck rules
3. Document aspirational failures (surface fatigue) separately from verified
4. Add main bearing sensors AN1/AN2 for future scope
5. Order tracking / resampling knowledge for variable-speed field data
6. Citation links to NREL source documents per field

---

## Recommended Next Development Step

**Build `frequency_reference.json` + populate `gear_failures.json` as a linked pair, then compute healthy baselines from the NREL healthy gearbox .mat files.**

Rationale: Every analysis technique in the review ultimately needs **(a) frequency targets to search** and **(b) failure signatures to match**. The NREL Round Robin report already publishes both in Tables 3.1, 3.2, and 2.5. Fixing the planetary GMF error and importing bearing frequencies is a bounded, verifiable task that unblocks FFT, peak detection, band energy, GMF, sideband, and envelope workflows simultaneously.

Concrete sequence:

1. Extract NREL Table 3.1/3.2 into `frequency_reference.json` (1800 + 1200 rpm)
2. Fix planetary kinematics and AN5 mapping in one canonical registry
3. Author `gear_failures.json` entries referencing frequency IDs and analysis methods
4. Process healthy gearbox signals → `baselines.json`
5. Add minimal `hypothesis_rules.json` connecting evidence patterns to failures with confidence weights

Until steps 1–4 are complete, the Screening Agent and Analysis Planner described in [`SYSTEM_DESIGN.md`](SYSTEM_DESIGN.md) **cannot produce defensible analyst reports** — only generic stage-level guesses.
