# Knowledge compile proposal — review

**Proposal ID:** `2026-06-23T12-19-02`
**Created:** 2026-06-23T12:19:02.953772+00:00

## Source documents

- `1048981.pdf` (hash `5cb0e25f…`)
- `53062.pdf` (hash `597b4458…`)
- `55207-2012-05GRCPhase1and2Overview.pdf` (hash `86411922…`)
- `bearing damage and failure analysis.pdf` (hash `f9474ccf…`)
- `envelope analysis.pdf` (hash `36f6f86b…`)
- `GridFM Prediction mechanism for WT.pdf` (hash `a0a12baa…`)
- `ISO-20816-1-2016.pdf` (hash `bc71abc7…`)
- `ISO-20816-2-2017.pdf` (hash `a39fa16d…`)
- `ISO-20816-3-2022.pdf` (hash `8558fe96…`)
- `ISO-20816-4-2018.pdf` (hash `14aec729…`)
- `ISO-20816-5-2018 copy.pdf` (hash `d4056b12…`)
- `ISO-20816-8-2018 copy.pdf` (hash `a976e218…`)
- `ISO-20816-9-2020.pdf` (hash `4b4c637f…`)
- `nrel_grc_gearbox_benchmark.md` (hash `55b72ebb…`)
- `Oil & Vibration Condition Monitoring for Wind Turbines.pdf` (hash `719bccf1…`)
- `order tracking.pdf` (hash `e87ec399…`)
- `pdfcoffee.com_vibration-analysis-cat-1-pdf-free copy.pdf` (hash `b1ba19f8…`)
- `Physics_Energy_Based_General_Purpose_Transformers.pdf` (hash `b5cef8ae…`)
- `SpectralKurtosisTheoryAReviewthroughSimulations--GJRE-Vol.XV-Issue.6.pdf` (hash `e785b1f9…`)
- `toaz.info-vibration-analysis-pr_debb469dc6c2491c554d4c9c72b86176.pdf` (hash `32874588…`)
- `Vibration Condition Monitoring Benchmarking Datasets (1).pdf` (hash `187b2acd…`)
- `Vibration.pdf` (hash `4df57f4e…`)
- `wind-capabilites-technology-innovation.pdf` (hash `8160a189…`)

## Errors

- ISO-20816-5-2018 copy.pdf (11/23): Stream has ended unexpectedly
- ISO-20816-8-2018 copy.pdf (12/23): Stream has ended unexpectedly
- pdfcoffee.com_vibration-analysis-cat-1-pdf-free copy.pdf (17/23): cryptography>=3.1 is required for AES algorithm

## Proposed changes

## File: `knowledge_graph.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

## File: `reasoning.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

### merge `chains` (+ ['R1', 'R2', 'R3'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "R1": {
    "summary": "Sensor AN3 (ring\u2011gear radial) records vibration that, when processed with sideband energy ratio (SER), can reveal scuffing damage on the high\u2011speed gear set.",
    "steps": [
      {
        "kind": "observation",
        "text": "AN3 is a ring\u2011gear radial accelerometer (6\u202fo\u2019clock) (L780\u2011L782)."
      },
      {
        "kind": "observation",
        "text": "Sideband energy ratio is used for gear\u2011damage detection (L888\u2011L890)."
      },
      {
        "kind": "inference",
        "text": "If SER on AN3 exceeds a threshold, it indicates scuffing on the gear set (R1)."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 780,
        "line_end": 782,
        "excerpt": "AN3 Ring gear radial 6 o\u2019clock"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 888,
        "line_end": 890,
        "excerpt": "sideband distributions were used to estimate the gear meshing condition and a sideband energy ratio was used to qualitatively evaluate the gear damage."
      }
    ]
  },
  "R2": {
    "summary": "Acceleration envelope analysis on AN7 (HSS radial) reveals bearing\u2011related defects such as BPFI peaks, which correspond to fretting corrosion in the HSS down\u2011wind bearing.",
    "steps": [
      {
        "kind": "observation",
        "text": "AN7 is a high\u2011speed\u2011shaft radial accelerometer (L784\u2011L787)."
      },
      {
        "kind": "observation",
        "text": "Acceleration enveloping detection is applied for early bearing damage (L889\u2011L891)."
      },
      {
        "kind": "inference",
        "text": "Envelope peaks (BPFI) on AN7 indicate fretting corrosion in the HSS down\u2011wind bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 784,
        "line_end": 787,
        "excerpt": "AN7 HSS radial"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 889,
        "line_end": 891,
        "excerpt": "acceleration enveloping detection technique was used."
      }
    ]
  },
  "R3": {
    "summary": "Sensor AN6 (ISS radial) together with envelope analysis can detect overheating and fretting corrosion in the intermediate\u2011speed down\u2011wind bearing.",
    "steps": [
      {
        "kind": "observation",
        "text": "AN6 is an intermediate\u2011speed\u2011shaft radial accelerometer (L783\u2011L787)."
      },
      {
        "kind": "observation",
        "text": "Table\u202f2.5 lists overheating of HSS down\u2011wind bearings and fretting corrosion of ISS gear set (L832\u2011L839)."
      },
      {
        "kind": "inference",
        "text": "Envelope peaks on AN6 that match bearing defect frequencies point to overheating/fretting corrosion in the ISS down\u2011wind bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 783,
        "line_end": 787,
        "excerpt": "AN6 ISS radial"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 832,
        "line_end": 839,
        "excerpt": "ISS Gear Set Fretting Corrosion ... ISS Upwind Bearing Assembly damage ... Plastic deformation, Scuffing, False brinelling, Debris dents, Contact Corrosion"
      }
    ]
  },
  "bearing_inner_race_peak_ims_upwind_1800": {
    "summary": "The envelope analysis of sensor AN6 reveals a distinct spectral peak at 73\u202fHz, which matches the theoretical inner\u2011race ball pass frequency for the intermediate speed shaft up\u2011wind bearing, indicating an inner\u2011race spall fault.",
    "steps": [
      {
        "kind": "observation",
        "text": "Envelope spectrum for AN6 shows 
```

## File: `sources_bibliography.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

### merge `sources` (+ ['src_1048981'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `component_registry.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

### merge `stages` (+ ['planetary_stage', 'low_speed_shaft', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "name": "Planetary Stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  }
}
```

### merge `sensor_registry` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "stage_primary": "planetary_stage",
    "component": "Ring gear"
  },
  "AN4": {
    "stage_primary": "planetary_stage",
    "component": "Ring gear"
  },
  "AN5": {
    "stage_primary": "low_speed_shaft",
    "component": "Low\u2011Speed Shaft"
  },
  "AN6": {
    "stage_primary": "intermediate_stage",
    "component": "Intermediate\u2011Speed Shaft"
  },
  "AN7": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft"
  },
  "AN8": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft downwind bearing"
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Planet carrier downwind"
  }
}
```

### merge `damage_locations` (+ ['damage_1', 'damage_2', 'damage_3'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "damage_1": {
    "component_id": "HS-ST gear set",
    "verified_failures": []
  },
  "damage_2": {
    "component_id": "HS-SH downwind bearings",
    "verified_failures": []
  },
  "damage_3": {
    "component_id": "IMS-ST gear set",
    "verified_failures": []
  },
  "damage_4": {
    "component_id": "IMS-SH upwind bearing",
    "verified_failures": []
  },
  "damage_5": {
    "component_id": "IMS-SH downwind bearings",
    "verified_failures": []
  },
  "damage_6": {
    "component_id": "Annulus/ring gear or sun pinion",
    "verified_failures": []
  },
  "damage_7": {
    "component_id": "Planet carrier upwind bearing",
    "verified_failures": []
  }
}
```

## File: `sensor_locations.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

### merge `sensors` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear radial 6 o\u2019clock",
    "direction": "radial"
  },
  "AN4": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear radial 12 o\u2019clock",
    "direction": "radial"
  },
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "LS\u2011SH radial",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "IMS\u2011SH radial",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "HS\u2011SH radial",
    "direction": "radial"
  },
  "AN8": {
    "location": "High\u2011Speed Shaft upwind bearing",
    "monitoring_region": "HS\u2011SH upwind bearing radial",
    "direction": "radial"
  },
  "AN9": {
    "location": "High\u2011Speed Shaft downwind bearing",
    "monitoring_region": "HS\u2011SH downwind bearing radial",
    "direction": "radial"
  },
  "AN10": {
    "location": "Planet carrier",
    "monitoring_region": "Carrier downwind radial",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ ['planetary_stage', 'low_speed_shaft', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "low_speed_shaft": [
    "AN5"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ]
}
```

## File: `gearbox_kinematics.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

### merge `operating_conditions` (+ ['main_shaft_rpm', 'high_speed_shaft_rpm'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "main_shaft_rpm": 22.09,
  "high_speed_shaft_rpm": 1800
}
```

### merge `gear_train` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "ratio": 5.71,
    "ring_gear_teeth": 99,
    "planet_gear_teeth": 39,
    "sun_pinion_teeth": 21
  },
  "intermediate_stage": {
    "ratio": 3.57,
    "gear_teeth": 82,
    "pinion_teeth": 23
  },
  "high_speed_stage": {
    "ratio": 4.0,
    "gear_teeth": 88,
    "pinion_teeth": 22
  }
}
```

### merge `sensor_to_stage_mapping` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": "planetary_stage",
  "AN4": "planetary_stage",
  "AN5": "low_speed_shaft",
  "AN6": "intermediate_stage",
  "AN7": "high_speed_stage",
  "AN8": "high_speed_stage",
  "AN9": "high_speed_stage",
  "AN10": "planetary_stage"
}
```

## File: `gearbox_structure.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

## File: `bearing_catalog.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

### merge `planet_carrier` (+ ['PLC-A', 'PLC-B'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "PLC-A": {
    "type": "fcCRB",
    "monitored_by_sensors": [
      "AN10"
    ]
  },
  "PLC-B": {
    "type": "fcCRB",
    "monitored_by_sensors": []
  }
}
```

### merge `high_speed_shaft` (+ ['HS-SH-A', 'HS-SH-B', 'HS-SH-C'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HS-SH-A": {
    "type": "CRB",
    "monitored_by_sensors": []
  },
  "HS-SH-B": {
    "type": "TRB",
    "monitored_by_sensors": []
  },
  "HS-SH-C": {
    "type": "TRB",
    "monitored_by_sensors": []
  }
}
```

### merge `intermediate_speed_shaft` (+ ['IMS-SH-A', 'IMS-SH-B', 'IMS-SH-C'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "IMS-SH-A": {
    "type": "CRB",
    "monitored_by_sensors": []
  },
  "IMS-SH-B": {
    "type": "TRB",
    "monitored_by_sensors": []
  },
  "IMS-SH-C": {
    "type": "TRB",
    "monitored_by_sensors": []
  }
}
```

### merge `low_speed_shaft` (+ ['LS-SH-A', 'LS-SH-B', 'LS-SH-C'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "LS-SH-A": {
    "type": "fcCRB",
    "monitored_by_sensors": []
  },
  "LS-SH-B": {
    "type": "TRB",
    "monitored_by_sensors": []
  },
  "LS-SH-C": {
    "type": "TRB",
    "monitored_by_sensors": []
  }
}
```

## File: `gearbox_damage_history.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "hss_gear_set",
    "failure_modes": [
      "scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "hss_downwind_bearing",
    "failure_modes": [
      "overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "iss_gear_set",
    "failure_modes": [
      "fretting_corrosion",
      "scuffing",
      "polishing_wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 1,
    "component": "",
    "failure_modes": [],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 1,
    "component": "HSS pinion",
    "failure_modes": [
      "fm_1"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HSS downwind bearing",
    "failure_modes": [
      "fm_2"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "ISS gear",
    "failure_modes": [
      "fm_3"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "ISS upwind bearing",
    "failure_modes": [
      "fm_4"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "ISS downwind bearing",
    "failure_modes": [
      "fm_5"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 1,
    "component": "HS-ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HS-SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "IMS-ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "IMS-SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "IMS-SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 6,
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "damage_location_id": "damage_6"
  },
  {
    "damage_number": 7,
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "damage_location_id": "damage_7"
  }
]
```

## File: `data_loader_metadata.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

### merge `operating_condition` (+ ['main_shaft_rpm', 'high_speed_shaft_rpm'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "main_shaft_rpm": 22.09,
  "high_speed_shaft_rpm": 1800
}
```

## File: `frequency_reference.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

### merge `operating_points` (+ ['primary'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "primary": {
    "id": "op_1800",
    "main_shaft_rpm": 22.09,
    "high_speed_shaft_rpm": 1800
  }
}
```

### merge `gear_mesh_frequencies` (+ ['planet_to_ring', 'sun_shaft_to_intermediate', 'intermediate_to_hss'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planet_to_ring": {
    "hz_at_1800": 36.45,
    "hz_at_1200": 24.3
  },
  "sun_shaft_to_intermediate": {
    "hz_at_1800": 7.5,
    "hz_at_1200": 5.0
  },
  "intermediate_to_hss": {
    "hz_at_1800": 660.0,
    "hz_at_1200": 440.0
  }
}
```

### merge `bearing_defect_frequencies` (+ ['HS-SH-A'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HS-SH-A": {
    "hz_at_1800": {
      "outer_race_bpfo": 8.49,
      "inner_race_bpfi": 11.51,
      "cage_ftf": 0.425
    },
    "hz_at_1200": {
      "outer_race_bpfo": 5.66,
      "inner_race_bpfi": 7.67,
      "cage_ftf": 0.283
    }
  }
}
```

### append to `envelope_bands_hz`

```json
[]
```

## File: `analysis_tool_catalog.json`

_The graph captures the explicit mapping between the twelve accelerometers (AN3‑AN10) used in the NREL Round Robin test, the gearbox components they monitor, the vibration‑based metrics (SER, envelope analysis) applied to those signals, and the documented failure modes observed after disassembly. This structure enables automated reasoning about which sensor‑metric combinations can reveal specific damage types, supporting future diagnostic algorithms._

### merge `tools` (+ ['rms'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rms": {
    "id": "rms",
    "name": "Root Mean Square",
    "domain": "time_domain"
  }
}
```

### append to `screening_sequence`

```json
[]
```

## File: `component_registry.json`

_Table 3.1 provides gear mesh frequencies: planet‑to‑ring 36.45 Hz at 1800 rpm and 24.3 Hz at 1200 rpm (L1161‑L1164); sun‑shaft to intermediate 172.5 Hz/115 Hz (L1163); intermediate to HSS 660 Hz/440 Hz (L1164). Table 3.2 lists HSS‑A bearing defect frequencies: outer race 8.49 Hz/5.66 Hz, inner race 11.51 Hz/7.67 Hz, cage 0.425 Hz/0.283 Hz (L1189‑L1190). Sections 3.2.3.3 and 3.2.3.1 identify sensors AN3, AN4 for planetary stage and AN7 for high‑speed stage (L1312‑L1314, L1261). Section 3.2.3.2 mentions AN6 for intermediate stage analysis (L1666). These extracted values are added to the knowledge base._

### merge `stages` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage', 'low_speed_shaft'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "name": "Planetary Stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  }
}
```

### merge `sensor_registry` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "stage_primary": "planetary_stage",
    "component": "Ring gear"
  },
  "AN4": {
    "stage_primary": "planetary_stage",
    "component": "Ring gear"
  },
  "AN5": {
    "stage_primary": "low_speed_shaft",
    "component": "Low\u2011Speed Shaft"
  },
  "AN6": {
    "stage_primary": "intermediate_stage",
    "component": "Intermediate\u2011Speed Shaft"
  },
  "AN7": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft"
  },
  "AN8": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft downwind bearing"
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Planet carrier downwind"
  }
}
```

## File: `sensor_locations.json`

_Table 3.1 provides gear mesh frequencies: planet‑to‑ring 36.45 Hz at 1800 rpm and 24.3 Hz at 1200 rpm (L1161‑L1164); sun‑shaft to intermediate 172.5 Hz/115 Hz (L1163); intermediate to HSS 660 Hz/440 Hz (L1164). Table 3.2 lists HSS‑A bearing defect frequencies: outer race 8.49 Hz/5.66 Hz, inner race 11.51 Hz/7.67 Hz, cage 0.425 Hz/0.283 Hz (L1189‑L1190). Sections 3.2.3.3 and 3.2.3.1 identify sensors AN3, AN4 for planetary stage and AN7 for high‑speed stage (L1312‑L1314, L1261). Section 3.2.3.2 mentions AN6 for intermediate stage analysis (L1666). These extracted values are added to the knowledge base._

### merge `sensors` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear radial 6 o\u2019clock",
    "direction": "radial"
  },
  "AN4": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear radial 12 o\u2019clock",
    "direction": "radial"
  },
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "LS\u2011SH radial",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "IMS\u2011SH radial",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "HS\u2011SH radial",
    "direction": "radial"
  },
  "AN8": {
    "location": "High\u2011Speed Shaft upwind bearing",
    "monitoring_region": "HS\u2011SH upwind bearing radial",
    "direction": "radial"
  },
  "AN9": {
    "location": "High\u2011Speed Shaft downwind bearing",
    "monitoring_region": "HS\u2011SH downwind bearing radial",
    "direction": "radial"
  },
  "AN10": {
    "location": "Planet carrier",
    "monitoring_region": "Carrier downwind radial",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ ['planetary_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "low_speed_shaft": [
    "AN5"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ]
}
```

## File: `gearbox_kinematics.json`

_Table 3.1 provides gear mesh frequencies: planet‑to‑ring 36.45 Hz at 1800 rpm and 24.3 Hz at 1200 rpm (L1161‑L1164); sun‑shaft to intermediate 172.5 Hz/115 Hz (L1163); intermediate to HSS 660 Hz/440 Hz (L1164). Table 3.2 lists HSS‑A bearing defect frequencies: outer race 8.49 Hz/5.66 Hz, inner race 11.51 Hz/7.67 Hz, cage 0.425 Hz/0.283 Hz (L1189‑L1190). Sections 3.2.3.3 and 3.2.3.1 identify sensors AN3, AN4 for planetary stage and AN7 for high‑speed stage (L1312‑L1314, L1261). Section 3.2.3.2 mentions AN6 for intermediate stage analysis (L1666). These extracted values are added to the knowledge base._

### merge `operating_conditions` (+ ['main_shaft_rpm', 'high_speed_shaft_rpm'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "main_shaft_rpm": 22.09,
  "high_speed_shaft_rpm": 1800
}
```

### merge `gear_train` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "ratio": 5.71,
    "ring_gear_teeth": 99,
    "planet_gear_teeth": 39,
    "sun_pinion_teeth": 21
  },
  "intermediate_stage": {
    "ratio": 3.57,
    "gear_teeth": 82,
    "pinion_teeth": 23
  },
  "high_speed_stage": {
    "ratio": 4.0,
    "gear_teeth": 88,
    "pinion_teeth": 22
  }
}
```

### merge `sensor_to_stage_mapping` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": "planetary_stage",
  "AN4": "planetary_stage",
  "AN5": "low_speed_shaft",
  "AN6": "intermediate_stage",
  "AN7": "high_speed_stage",
  "AN8": "high_speed_stage",
  "AN9": "high_speed_stage",
  "AN10": "planetary_stage"
}
```

## File: `frequency_reference.json`

_Table 3.1 provides gear mesh frequencies: planet‑to‑ring 36.45 Hz at 1800 rpm and 24.3 Hz at 1200 rpm (L1161‑L1164); sun‑shaft to intermediate 172.5 Hz/115 Hz (L1163); intermediate to HSS 660 Hz/440 Hz (L1164). Table 3.2 lists HSS‑A bearing defect frequencies: outer race 8.49 Hz/5.66 Hz, inner race 11.51 Hz/7.67 Hz, cage 0.425 Hz/0.283 Hz (L1189‑L1190). Sections 3.2.3.3 and 3.2.3.1 identify sensors AN3, AN4 for planetary stage and AN7 for high‑speed stage (L1312‑L1314, L1261). Section 3.2.3.2 mentions AN6 for intermediate stage analysis (L1666). These extracted values are added to the knowledge base._

### merge `gear_mesh_frequencies` (+ ['planet_to_ring', 'sun_shaft_to_intermediate', 'intermediate_to_hss'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planet_to_ring": {
    "hz_at_1800": 36.45,
    "hz_at_1200": 24.3
  },
  "sun_shaft_to_intermediate": {
    "hz_at_1800": 7.5,
    "hz_at_1200": 5.0
  },
  "intermediate_to_hss": {
    "hz_at_1800": 660.0,
    "hz_at_1200": 440.0
  }
}
```

### merge `bearing_defect_frequencies` (+ ['HS-SH-A'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HS-SH-A": {
    "hz_at_1800": {
      "outer_race_bpfo": 8.49,
      "inner_race_bpfi": 11.51,
      "cage_ftf": 0.425
    },
    "hz_at_1200": {
      "outer_race_bpfo": 5.66,
      "inner_race_bpfi": 7.67,
      "cage_ftf": 0.283
    }
  }
}
```

## File: `sources_bibliography.json`

_Derived from 1048981.pdf_

### merge `sources` (+ ['1048981.pdf'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `hypothesis_rules.json`

_Derived from 1048981.pdf_

### append to `hypothesis_rules`

```json
[
  {
    "id": "bearing_inner_race_peak_ims_upwind_1800",
    "failure_mode": "inner race spall",
    "component": "intermediate speed shaft upwind bearing",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope spectrum for AN6 shows a peak at 73\u202fHz corresponding to the inner\u2011race ball pass frequency (BPFI) of the intermediate speed shaft up\u2011wind bearing."
  },
  {
    "id": "bearing_inner_race_peak_hss_downwind_1800",
    "failure_mode": "inner race spall",
    "component": "high speed shaft downwind bearing",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN7"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope spectra for AN6 and AN7 show peaks at ~345\u202fHz matching the calculated BPFI of the high\u2011speed shaft down\u2011wind bearing."
  },
  {
    "id": "envelope_bearing_peak_detection",
    "failure_mode": "bearing_defect",
    "component": "bearing",
    "source_ids": [
      "envelope_analysis.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "peaks at bearing characteristic frequencies in envelope spectrum"
      ]
    },
    "note": "Envelope analysis reveals peaks at RPFO, BPFI, BSF, and FTF indicating bearing faults."
  },
  {
    "id": "ims_weak_signature_rule",
    "failure_mode": "intermediate_stage_gear_damage",
    "component": "intermediate_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "trend_analysis"
      ],
      "conditions": [
        "RMS screening normal"
      ]
    },
    "note": "Weak single-file vibration signatures on AN6 indicate IMS gear damage."
  },
  {
    "id": "high_speed_scuffing_rule",
    "failure_mode": "high_speed_stage_scuffing",
    "component": "high_speed_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7"
      ],
      "analyses": [
        "spectral_harmonic"
      ],
      "conditions": [
        "elevated_harmonic_near_660Hz"
      ]
    },
    "note": "Elevated gear mesh harmonics near 660\u202fHz on AN7 indicate HS\u2011ST scuffing."
  },
  {
    "id": "bearing_defect_envelope_rule",
    "failure_mode": "bearing_defect",
    "component": "high_speed_shaft",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "bearing_defect_implicated"
      ]
    },
    "note": "Envelope analysis on AN9 supports bearing defect discrimination (BPFI/BPFO)."
  }
]
```

## File: `reasoning.json`

_Derived from 1048981.pdf_

### merge `chains` (+ ['bearing_inner_race_peak_ims_upwind_1800', 'bearing_inner_race_peak_hss_downwind_1800'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "R1": {
    "summary": "Sensor AN3 (ring\u2011gear radial) records vibration that, when processed with sideband energy ratio (SER), can reveal scuffing damage on the high\u2011speed gear set.",
    "steps": [
      {
        "kind": "observation",
        "text": "AN3 is a ring\u2011gear radial accelerometer (6\u202fo\u2019clock) (L780\u2011L782)."
      },
      {
        "kind": "observation",
        "text": "Sideband energy ratio is used for gear\u2011damage detection (L888\u2011L890)."
      },
      {
        "kind": "inference",
        "text": "If SER on AN3 exceeds a threshold, it indicates scuffing on the gear set (R1)."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 780,
        "line_end": 782,
        "excerpt": "AN3 Ring gear radial 6 o\u2019clock"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 888,
        "line_end": 890,
        "excerpt": "sideband distributions were used to estimate the gear meshing condition and a sideband energy ratio was used to qualitatively evaluate the gear damage."
      }
    ]
  },
  "R2": {
    "summary": "Acceleration envelope analysis on AN7 (HSS radial) reveals bearing\u2011related defects such as BPFI peaks, which correspond to fretting corrosion in the HSS down\u2011wind bearing.",
    "steps": [
      {
        "kind": "observation",
        "text": "AN7 is a high\u2011speed\u2011shaft radial accelerometer (L784\u2011L787)."
      },
      {
        "kind": "observation",
        "text": "Acceleration enveloping detection is applied for early bearing damage (L889\u2011L891)."
      },
      {
        "kind": "inference",
        "text": "Envelope peaks (BPFI) on AN7 indicate fretting corrosion in the HSS down\u2011wind bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 784,
        "line_end": 787,
        "excerpt": "AN7 HSS radial"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 889,
        "line_end": 891,
        "excerpt": "acceleration enveloping detection technique was used."
      }
    ]
  },
  "R3": {
    "summary": "Sensor AN6 (ISS radial) together with envelope analysis can detect overheating and fretting corrosion in the intermediate\u2011speed down\u2011wind bearing.",
    "steps": [
      {
        "kind": "observation",
        "text": "AN6 is an intermediate\u2011speed\u2011shaft radial accelerometer (L783\u2011L787)."
      },
      {
        "kind": "observation",
        "text": "Table\u202f2.5 lists overheating of HSS down\u2011wind bearings and fretting corrosion of ISS gear set (L832\u2011L839)."
      },
      {
        "kind": "inference",
        "text": "Envelope peaks on AN6 that match bearing defect frequencies point to overheating/fretting corrosion in the ISS down\u2011wind bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 783,
        "line_end": 787,
        "excerpt": "AN6 ISS radial"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 832,
        "line_end": 839,
        "excerpt": "ISS Gear Set Fretting Corrosion ... ISS Upwind Bearing Assembly damage ... Plastic deformation, Scuffing, False brinelling, Debris dents, Contact Corrosion"
      }
    ]
  },
  "bearing_inner_race_peak_ims_upwind_1800": {
    "summary": "The envelope analysis of sensor AN6 reveals a distinct spectral peak at 73\u202fHz, which matches the theoretical inner\u2011race ball pass frequency for the intermediate speed shaft up\u2011wind bearing, indicating an inner\u2011race spall fault.",
    "steps": [
      {
        "kind": "observation",
        "text": "Envelope spectrum for AN6 shows 
```

## File: `frequency_reference.json`

_Derived from 1048981.pdf_

### merge `gear_mesh_frequencies` (+ ['intermediate_to_hss'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planet_to_ring": {
    "hz_at_1800": 36.45,
    "hz_at_1200": 24.3
  },
  "sun_shaft_to_intermediate": {
    "hz_at_1800": 7.5,
    "hz_at_1200": 5.0
  },
  "intermediate_to_hss": {
    "hz_at_1800": 660.0,
    "hz_at_1200": 440.0
  }
}
```

## File: `component_registry.json`

_The document identifies sensor AN3 as being close to bearing H on the high‑speed shaft (L3475‑L3479), sensor AN6 as adjacent to bearing D on the intermediate shaft (L3504‑L3506), and sensor AN5 as monitoring the low‑speed shaft/annulus gear (L3755‑L3757). These statements provide the factual basis for mapping AN3, AN4, AN10 to the planetary stage, AN6 to the intermediate stage, AN7‑AN9 to the high‑speed stage, and AN5 to the low‑speed shaft. The same source also confirms the presence of two defective bearings (HS‑SH‑A and IMS‑SH‑A) detected via wavelet envelope analysis (L3475‑L3479, L3504‑L3506). Frequency reference values for gear‑mesh and bearing‑defect frequencies are already present in the knowledge base and are retained unchanged._

### merge `stages` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage', 'low_speed_shaft'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "name": "Planetary Stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  }
}
```

### merge `sensor_registry` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "stage_primary": "planetary_stage",
    "component": "Ring gear"
  },
  "AN4": {
    "stage_primary": "planetary_stage",
    "component": "Ring gear"
  },
  "AN5": {
    "stage_primary": "low_speed_shaft",
    "component": "Low\u2011Speed Shaft"
  },
  "AN6": {
    "stage_primary": "intermediate_stage",
    "component": "Intermediate\u2011Speed Shaft"
  },
  "AN7": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft"
  },
  "AN8": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft downwind bearing"
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Planet carrier downwind"
  }
}
```

### merge `damage_locations` (+ ['damage_1'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "damage_1": {
    "component_id": "HS-ST gear set",
    "verified_failures": []
  },
  "damage_2": {
    "component_id": "HS-SH downwind bearings",
    "verified_failures": []
  },
  "damage_3": {
    "component_id": "IMS-ST gear set",
    "verified_failures": []
  },
  "damage_4": {
    "component_id": "IMS-SH upwind bearing",
    "verified_failures": []
  },
  "damage_5": {
    "component_id": "IMS-SH downwind bearings",
    "verified_failures": []
  },
  "damage_6": {
    "component_id": "Annulus/ring gear or sun pinion",
    "verified_failures": []
  },
  "damage_7": {
    "component_id": "Planet carrier upwind bearing",
    "verified_failures": []
  }
}
```

## File: `sensor_locations.json`

_The document identifies sensor AN3 as being close to bearing H on the high‑speed shaft (L3475‑L3479), sensor AN6 as adjacent to bearing D on the intermediate shaft (L3504‑L3506), and sensor AN5 as monitoring the low‑speed shaft/annulus gear (L3755‑L3757). These statements provide the factual basis for mapping AN3, AN4, AN10 to the planetary stage, AN6 to the intermediate stage, AN7‑AN9 to the high‑speed stage, and AN5 to the low‑speed shaft. The same source also confirms the presence of two defective bearings (HS‑SH‑A and IMS‑SH‑A) detected via wavelet envelope analysis (L3475‑L3479, L3504‑L3506). Frequency reference values for gear‑mesh and bearing‑defect frequencies are already present in the knowledge base and are retained unchanged._

### merge `sensors` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear radial 6 o\u2019clock",
    "direction": "radial"
  },
  "AN4": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear radial 12 o\u2019clock",
    "direction": "radial"
  },
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "LS\u2011SH radial",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "IMS\u2011SH radial",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "HS\u2011SH radial",
    "direction": "radial"
  },
  "AN8": {
    "location": "High\u2011Speed Shaft upwind bearing",
    "monitoring_region": "HS\u2011SH upwind bearing radial",
    "direction": "radial"
  },
  "AN9": {
    "location": "High\u2011Speed Shaft downwind bearing",
    "monitoring_region": "HS\u2011SH downwind bearing radial",
    "direction": "radial"
  },
  "AN10": {
    "location": "Planet carrier",
    "monitoring_region": "Carrier downwind radial",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage', 'low_speed_shaft'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "low_speed_shaft": [
    "AN5"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ]
}
```

## File: `gearbox_kinematics.json`

_The document identifies sensor AN3 as being close to bearing H on the high‑speed shaft (L3475‑L3479), sensor AN6 as adjacent to bearing D on the intermediate shaft (L3504‑L3506), and sensor AN5 as monitoring the low‑speed shaft/annulus gear (L3755‑L3757). These statements provide the factual basis for mapping AN3, AN4, AN10 to the planetary stage, AN6 to the intermediate stage, AN7‑AN9 to the high‑speed stage, and AN5 to the low‑speed shaft. The same source also confirms the presence of two defective bearings (HS‑SH‑A and IMS‑SH‑A) detected via wavelet envelope analysis (L3475‑L3479, L3504‑L3506). Frequency reference values for gear‑mesh and bearing‑defect frequencies are already present in the knowledge base and are retained unchanged._

### merge `operating_conditions` (+ ['main_shaft_rpm', 'high_speed_shaft_rpm'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "main_shaft_rpm": 22.09,
  "high_speed_shaft_rpm": 1800
}
```

### merge `gear_train` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "ratio": 5.71,
    "ring_gear_teeth": 99,
    "planet_gear_teeth": 39,
    "sun_pinion_teeth": 21
  },
  "intermediate_stage": {
    "ratio": 3.57,
    "gear_teeth": 82,
    "pinion_teeth": 23
  },
  "high_speed_stage": {
    "ratio": 4.0,
    "gear_teeth": 88,
    "pinion_teeth": 22
  }
}
```

### merge `sensor_to_stage_mapping` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": "planetary_stage",
  "AN4": "planetary_stage",
  "AN5": "low_speed_shaft",
  "AN6": "intermediate_stage",
  "AN7": "high_speed_stage",
  "AN8": "high_speed_stage",
  "AN9": "high_speed_stage",
  "AN10": "planetary_stage"
}
```

## File: `gearbox_structure.json`

_The document identifies sensor AN3 as being close to bearing H on the high‑speed shaft (L3475‑L3479), sensor AN6 as adjacent to bearing D on the intermediate shaft (L3504‑L3506), and sensor AN5 as monitoring the low‑speed shaft/annulus gear (L3755‑L3757). These statements provide the factual basis for mapping AN3, AN4, AN10 to the planetary stage, AN6 to the intermediate stage, AN7‑AN9 to the high‑speed stage, and AN5 to the low‑speed shaft. The same source also confirms the presence of two defective bearings (HS‑SH‑A and IMS‑SH‑A) detected via wavelet envelope analysis (L3475‑L3479, L3504‑L3506). Frequency reference values for gear‑mesh and bearing‑defect frequencies are already present in the knowledge base and are retained unchanged._

## File: `bearing_catalog.json`

_The document identifies sensor AN3 as being close to bearing H on the high‑speed shaft (L3475‑L3479), sensor AN6 as adjacent to bearing D on the intermediate shaft (L3504‑L3506), and sensor AN5 as monitoring the low‑speed shaft/annulus gear (L3755‑L3757). These statements provide the factual basis for mapping AN3, AN4, AN10 to the planetary stage, AN6 to the intermediate stage, AN7‑AN9 to the high‑speed stage, and AN5 to the low‑speed shaft. The same source also confirms the presence of two defective bearings (HS‑SH‑A and IMS‑SH‑A) detected via wavelet envelope analysis (L3475‑L3479, L3504‑L3506). Frequency reference values for gear‑mesh and bearing‑defect frequencies are already present in the knowledge base and are retained unchanged._

### merge `HS-SH-A` (+ ['PLC-A'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "PLC-A": {
    "type": "FAG 3222",
    "monitored_by_sensors": [
      "AN3",
      "AN10"
    ]
  }
}
```

### merge `IMS-SH-A` (+ ['PLC-A'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "PLC-A": {
    "type": "NU 2220 ECM",
    "monitored_by_sensors": [
      "AN6"
    ]
  }
}
```

## File: `gearbox_damage_history.json`

_The document identifies sensor AN3 as being close to bearing H on the high‑speed shaft (L3475‑L3479), sensor AN6 as adjacent to bearing D on the intermediate shaft (L3504‑L3506), and sensor AN5 as monitoring the low‑speed shaft/annulus gear (L3755‑L3757). These statements provide the factual basis for mapping AN3, AN4, AN10 to the planetary stage, AN6 to the intermediate stage, AN7‑AN9 to the high‑speed stage, and AN5 to the low‑speed shaft. The same source also confirms the presence of two defective bearings (HS‑SH‑A and IMS‑SH‑A) detected via wavelet envelope analysis (L3475‑L3479, L3504‑L3506). Frequency reference values for gear‑mesh and bearing‑defect frequencies are already present in the knowledge base and are retained unchanged._

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "hss_gear_set",
    "failure_modes": [
      "scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "hss_downwind_bearing",
    "failure_modes": [
      "overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "iss_gear_set",
    "failure_modes": [
      "fretting_corrosion",
      "scuffing",
      "polishing_wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 1,
    "component": "",
    "failure_modes": [],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 1,
    "component": "HSS pinion",
    "failure_modes": [
      "fm_1"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HSS downwind bearing",
    "failure_modes": [
      "fm_2"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "ISS gear",
    "failure_modes": [
      "fm_3"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "ISS upwind bearing",
    "failure_modes": [
      "fm_4"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "ISS downwind bearing",
    "failure_modes": [
      "fm_5"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 1,
    "component": "HS-ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HS-SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "IMS-ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "IMS-SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "IMS-SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 6,
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "damage_location_id": "damage_6"
  },
  {
    "damage_number": 7,
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "damage_location_id": "damage_7"
  }
]
```

## File: `data_loader_metadata.json`

_The document identifies sensor AN3 as being close to bearing H on the high‑speed shaft (L3475‑L3479), sensor AN6 as adjacent to bearing D on the intermediate shaft (L3504‑L3506), and sensor AN5 as monitoring the low‑speed shaft/annulus gear (L3755‑L3757). These statements provide the factual basis for mapping AN3, AN4, AN10 to the planetary stage, AN6 to the intermediate stage, AN7‑AN9 to the high‑speed stage, and AN5 to the low‑speed shaft. The same source also confirms the presence of two defective bearings (HS‑SH‑A and IMS‑SH‑A) detected via wavelet envelope analysis (L3475‑L3479, L3504‑L3506). Frequency reference values for gear‑mesh and bearing‑defect frequencies are already present in the knowledge base and are retained unchanged._

## File: `frequency_reference.json`

_The document identifies sensor AN3 as being close to bearing H on the high‑speed shaft (L3475‑L3479), sensor AN6 as adjacent to bearing D on the intermediate shaft (L3504‑L3506), and sensor AN5 as monitoring the low‑speed shaft/annulus gear (L3755‑L3757). These statements provide the factual basis for mapping AN3, AN4, AN10 to the planetary stage, AN6 to the intermediate stage, AN7‑AN9 to the high‑speed stage, and AN5 to the low‑speed shaft. The same source also confirms the presence of two defective bearings (HS‑SH‑A and IMS‑SH‑A) detected via wavelet envelope analysis (L3475‑L3479, L3504‑L3506). Frequency reference values for gear‑mesh and bearing‑defect frequencies are already present in the knowledge base and are retained unchanged._

### merge `operating_points` (+ ['primary'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "primary": {
    "id": "op_1800",
    "main_shaft_rpm": 22.09,
    "high_speed_shaft_rpm": 1800
  }
}
```

### merge `gear_mesh_frequencies` (+ ['planet_to_ring', 'sun_shaft_to_intermediate', 'intermediate_to_hss'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planet_to_ring": {
    "hz_at_1800": 36.45,
    "hz_at_1200": 24.3
  },
  "sun_shaft_to_intermediate": {
    "hz_at_1800": 7.5,
    "hz_at_1200": 5.0
  },
  "intermediate_to_hss": {
    "hz_at_1800": 660.0,
    "hz_at_1200": 440.0
  }
}
```

### merge `bearing_defect_frequencies` (+ ['HS-SH-A'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HS-SH-A": {
    "hz_at_1800": {
      "outer_race_bpfo": 8.49,
      "inner_race_bpfi": 11.51,
      "cage_ftf": 0.425
    },
    "hz_at_1200": {
      "outer_race_bpfo": 5.66,
      "inner_race_bpfi": 7.67,
      "cage_ftf": 0.283
    }
  }
}
```

### append to `envelope_bands_hz`

```json
[]
```

## File: `analysis_tool_catalog.json`

_The document identifies sensor AN3 as being close to bearing H on the high‑speed shaft (L3475‑L3479), sensor AN6 as adjacent to bearing D on the intermediate shaft (L3504‑L3506), and sensor AN5 as monitoring the low‑speed shaft/annulus gear (L3755‑L3757). These statements provide the factual basis for mapping AN3, AN4, AN10 to the planetary stage, AN6 to the intermediate stage, AN7‑AN9 to the high‑speed stage, and AN5 to the low‑speed shaft. The same source also confirms the presence of two defective bearings (HS‑SH‑A and IMS‑SH‑A) detected via wavelet envelope analysis (L3475‑L3479, L3504‑L3506). Frequency reference values for gear‑mesh and bearing‑defect frequencies are already present in the knowledge base and are retained unchanged._

### merge `tools` (+ ['rms'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rms": {
    "id": "rms",
    "name": "Root Mean Square",
    "domain": "time_domain"
  }
}
```

### append to `screening_sequence`

```json
[]
```

## File: `gear_failures.json`

_Table 10.6 (L5205‑L5208) lists five identified damage components and their severity levels, providing concrete failure‑mode information. Table 10.2 (L4962‑L4972) defines the mapping of sensors AN5‑AN9 to gearbox components, enabling an update of the sensor‑to‑stage registry._

### merge `failure_modes` (+ ['fm_1', 'fm_2', 'fm_3', 'fm_4', 'fm_5'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_1": {
    "name": "HSS pinion gear tooth failure",
    "description": "Gear tooth failure on the high\u2011speed\u2011shaft (HSS) pinion identified as a high\u2011severity defect.",
    "symptoms": [
      "High severity vibration amplitude at the HSS pinion gear mesh frequency",
      "Prominent sidebands around the gear mesh frequency"
    ],
    "recommended_actions": [
      "Inspect the HSS pinion gear for pitting or cracking",
      "Replace or re\u2011machine the damaged gear as required"
    ]
  },
  "fm_2": {
    "name": "HSS downwind bearing outer\u2011race failure and misalignment",
    "description": "Outer\u2011race defect and possible misalignment in the downwind bearing of the high\u2011speed shaft.",
    "symptoms": [
      "High severity bearing\u2011related frequency peaks (BPFO, BPFI) and asymmetric sidebands",
      "Amplitude of the second harmonic of BPFO (\u2248172\u202fHz) markedly higher than the fundamental"
    ],
    "recommended_actions": [
      "Perform bearing vibration analysis to confirm outer\u2011race damage",
      "Replace the downwind bearing and verify proper alignment"
    ]
  },
  "fm_3": {
    "name": "ISS gear early\u2011stage failure",
    "description": "Early\u2011stage fault on the intermediate\u2011speed (ISS) gear, observed as a low\u2011severity defect.",
    "symptoms": [
      "Low\u2011level increase in gear mesh frequency amplitude for the ISS gear",
      "Presence of sidebands with low severity rating"
    ],
    "recommended_actions": [
      "Monitor the ISS gear for progression of the defect",
      "Consider targeted inspection or re\u2011conditioning if severity increases"
    ]
  },
  "fm_4": {
    "name": "ISS upwind bearing inner\u2011race failure and misalignment",
    "description": "Inner\u2011race defect and possible misalignment in the upwind bearing of the intermediate\u2011speed shaft.",
    "symptoms": [
      "Medium severity bearing\u2011related frequency peaks (BPFO/BPFI) with uneven sideband amplitudes",
      "Detected sideband asymmetry indicating misalignment"
    ],
    "recommended_actions": [
      "Inspect the upwind bearing for inner\u2011race damage",
      "Replace the bearing and correct any shaft misalignment"
    ]
  },
  "fm_5": {
    "name": "ISS downwind bearing outer\u2011race failure",
    "description": "Outer\u2011race defect in the downwind bearing of the intermediate\u2011speed shaft, identified as a high\u2011severity fault.",
    "symptoms": [
      "High severity BPFO/BPFI peaks with strong sideband activity",
      "Significant amplitude increase in bearing defect frequencies"
    ],
    "recommended_actions": [
      "Replace the downwind bearing on the ISS shaft",
      "Verify proper bearing preload and alignment after replacement"
    ]
  },
  "FM_CREEP": {
    "name": "Creep",
    "description": "Outer ring creep caused by unbalanced loads on the shaft, leading to distortion of bearing rings and increased noise and heat.",
    "symptoms": [
      "Increased noise levels",
      "Elevated temperature",
      "Poor positioning of the bearing"
    ],
    "recommended_actions": [
      "Eliminate the source of the unbalance",
      "Rebalance the machine"
    ]
  },
  "FM_FALSE_BRINNELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions at rolling element spacing caused by micromovements, vibrations, or standstill conditions, often accompanied by rust at the bottom of the depressions.",
    "symptoms": [
      "Depressions at rolling element spacing",
      "Possible rust at the bottom of depressions",
      "Surface appears reddish\u2011brown (grease lubricated) or shiny (oil lubricated)"
    ],
    "recommended_actions": [
      "Reduce vibration and avoid prolonged standstill",
      "Ensure proper mounting and perpendicularity of shaft/housing shoulders",
      "Improve sealing to limit moisture ingress"
    ]
  },
  "FM_FRETTING_CORROSION": {
    "name": "Fretting Corrosion",
    "des
```

## File: `component_registry.json`

_Table 10.6 (L5205‑L5208) lists five identified damage components and their severity levels, providing concrete failure‑mode information. Table 10.2 (L4962‑L4972) defines the mapping of sensors AN5‑AN9 to gearbox components, enabling an update of the sensor‑to‑stage registry._

### merge `stages` (+ ['planetary_stage', 'low_speed_shaft', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "name": "Planetary Stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  }
}
```

### merge `sensor_registry` (+ ['AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "stage_primary": "planetary_stage",
    "component": "Ring gear"
  },
  "AN4": {
    "stage_primary": "planetary_stage",
    "component": "Ring gear"
  },
  "AN5": {
    "stage_primary": "low_speed_shaft",
    "component": "Low\u2011Speed Shaft"
  },
  "AN6": {
    "stage_primary": "intermediate_stage",
    "component": "Intermediate\u2011Speed Shaft"
  },
  "AN7": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft"
  },
  "AN8": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft downwind bearing"
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Planet carrier downwind"
  }
}
```

## File: `sensor_locations.json`

_Table 10.6 (L5205‑L5208) lists five identified damage components and their severity levels, providing concrete failure‑mode information. Table 10.2 (L4962‑L4972) defines the mapping of sensors AN5‑AN9 to gearbox components, enabling an update of the sensor‑to‑stage registry._

### merge `sensors` (+ ['AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear radial 6 o\u2019clock",
    "direction": "radial"
  },
  "AN4": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear radial 12 o\u2019clock",
    "direction": "radial"
  },
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "LS\u2011SH radial",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "IMS\u2011SH radial",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "HS\u2011SH radial",
    "direction": "radial"
  },
  "AN8": {
    "location": "High\u2011Speed Shaft upwind bearing",
    "monitoring_region": "HS\u2011SH upwind bearing radial",
    "direction": "radial"
  },
  "AN9": {
    "location": "High\u2011Speed Shaft downwind bearing",
    "monitoring_region": "HS\u2011SH downwind bearing radial",
    "direction": "radial"
  },
  "AN10": {
    "location": "Planet carrier",
    "monitoring_region": "Carrier downwind radial",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ ['planetary_stage', 'low_speed_shaft', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "low_speed_shaft": [
    "AN5"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ]
}
```

## File: `gearbox_damage_history.json`

_Table 10.6 (L5205‑L5208) lists five identified damage components and their severity levels, providing concrete failure‑mode information. Table 10.2 (L4962‑L4972) defines the mapping of sensors AN5‑AN9 to gearbox components, enabling an update of the sensor‑to‑stage registry._

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "hss_gear_set",
    "failure_modes": [
      "scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "hss_downwind_bearing",
    "failure_modes": [
      "overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "iss_gear_set",
    "failure_modes": [
      "fretting_corrosion",
      "scuffing",
      "polishing_wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 1,
    "component": "",
    "failure_modes": [],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 1,
    "component": "HSS pinion",
    "failure_modes": [
      "fm_1"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HSS downwind bearing",
    "failure_modes": [
      "fm_2"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "ISS gear",
    "failure_modes": [
      "fm_3"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "ISS upwind bearing",
    "failure_modes": [
      "fm_4"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "ISS downwind bearing",
    "failure_modes": [
      "fm_5"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 1,
    "component": "HS-ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HS-SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "IMS-ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "IMS-SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "IMS-SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 6,
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "damage_location_id": "damage_6"
  },
  {
    "damage_number": 7,
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "damage_location_id": "damage_7"
  }
]
```

## File: `data_loader_metadata.json`

_Table 10.6 (L5205‑L5208) lists five identified damage components and their severity levels, providing concrete failure‑mode information. Table 10.2 (L4962‑L4972) defines the mapping of sensors AN5‑AN9 to gearbox components, enabling an update of the sensor‑to‑stage registry._

## File: `frequency_reference.json`

_Table 10.6 (L5205‑L5208) lists five identified damage components and their severity levels, providing concrete failure‑mode information. Table 10.2 (L4962‑L4972) defines the mapping of sensors AN5‑AN9 to gearbox components, enabling an update of the sensor‑to‑stage registry._

### merge `operating_points` (+ ['primary'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "primary": {
    "id": "op_1800",
    "main_shaft_rpm": 22.09,
    "high_speed_shaft_rpm": 1800
  }
}
```

### merge `gear_mesh_frequencies` (+ ['planet_to_ring', 'sun_shaft_to_intermediate', 'intermediate_to_hss'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planet_to_ring": {
    "hz_at_1800": 36.45,
    "hz_at_1200": 24.3
  },
  "sun_shaft_to_intermediate": {
    "hz_at_1800": 7.5,
    "hz_at_1200": 5.0
  },
  "intermediate_to_hss": {
    "hz_at_1800": 660.0,
    "hz_at_1200": 440.0
  }
}
```

### merge `bearing_defect_frequencies` (+ ['HS-SH-A'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HS-SH-A": {
    "hz_at_1800": {
      "outer_race_bpfo": 8.49,
      "inner_race_bpfi": 11.51,
      "cage_ftf": 0.425
    },
    "hz_at_1200": {
      "outer_race_bpfo": 5.66,
      "inner_race_bpfi": 7.67,
      "cage_ftf": 0.283
    }
  }
}
```

### append to `envelope_bands_hz`

```json
[]
```

## File: `analysis_tool_catalog.json`

_Table 10.6 (L5205‑L5208) lists five identified damage components and their severity levels, providing concrete failure‑mode information. Table 10.2 (L4962‑L4972) defines the mapping of sensors AN5‑AN9 to gearbox components, enabling an update of the sensor‑to‑stage registry._

### merge `tools` (+ ['rms'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rms": {
    "id": "rms",
    "name": "Root Mean Square",
    "domain": "time_domain"
  }
}
```

### append to `screening_sequence`

```json
[]
```

## File: `sources_bibliography.json`

_The report provides the nameplate data for the Jahnel‑Kestermann gearbox, including a gear ratio of 1:81.491 and rotational speeds of 22.21 rpm (main shaft) and 1810 rpm (high‑speed shaft) (see L150‑L159)._

### merge `sources` (+ ['53062'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `component_registry.json`

_The report provides the nameplate data for the Jahnel‑Kestermann gearbox, including a gear ratio of 1:81.491 and rotational speeds of 22.21 rpm (main shaft) and 1810 rpm (high‑speed shaft) (see L150‑L159)._

## File: `gearbox_kinematics.json`

_The report provides the nameplate data for the Jahnel‑Kestermann gearbox, including a gear ratio of 1:81.491 and rotational speeds of 22.21 rpm (main shaft) and 1810 rpm (high‑speed shaft) (see L150‑L159)._

### merge `operating_conditions` (+ ['main_shaft_rpm', 'high_speed_shaft_rpm'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "main_shaft_rpm": 22.09,
  "high_speed_shaft_rpm": 1800
}
```

## File: `sources_bibliography.json`

_The source document (L13‑L15) lists the title, authors, and year of the conference paper, providing sufficient bibliographic information to add a new entry._

### merge `sources` (+ ['GRCPhase1and2_2012'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `gear_failures.json`

_The added failure modes are directly described in the source document (e.g., creep at L1353‑L1357, false brinelling at L2660‑L2664, fretting corrosion at L2597‑L2604, electrical erosion at L2718‑L2724, adhesive wear at L2398‑L2405, abrasive wear at L2310‑L2314, corrosion at L2515‑L2522, and plastic deformation at L2848‑L2854)._

### merge `failure_modes` (+ ['FM_CREEP', 'FM_FALSE_BRINNELLING', 'FM_FRETTING_CORROSION', 'FM_ELECTRICAL_EROSION', 'FM_ADHESIVE_WEAR', 'FM_ABRASIVE_WEAR', 'FM_CORROSION', 'FM_PLASTIC_DEFORMATION'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_1": {
    "name": "HSS pinion gear tooth failure",
    "description": "Gear tooth failure on the high\u2011speed\u2011shaft (HSS) pinion identified as a high\u2011severity defect.",
    "symptoms": [
      "High severity vibration amplitude at the HSS pinion gear mesh frequency",
      "Prominent sidebands around the gear mesh frequency"
    ],
    "recommended_actions": [
      "Inspect the HSS pinion gear for pitting or cracking",
      "Replace or re\u2011machine the damaged gear as required"
    ]
  },
  "fm_2": {
    "name": "HSS downwind bearing outer\u2011race failure and misalignment",
    "description": "Outer\u2011race defect and possible misalignment in the downwind bearing of the high\u2011speed shaft.",
    "symptoms": [
      "High severity bearing\u2011related frequency peaks (BPFO, BPFI) and asymmetric sidebands",
      "Amplitude of the second harmonic of BPFO (\u2248172\u202fHz) markedly higher than the fundamental"
    ],
    "recommended_actions": [
      "Perform bearing vibration analysis to confirm outer\u2011race damage",
      "Replace the downwind bearing and verify proper alignment"
    ]
  },
  "fm_3": {
    "name": "ISS gear early\u2011stage failure",
    "description": "Early\u2011stage fault on the intermediate\u2011speed (ISS) gear, observed as a low\u2011severity defect.",
    "symptoms": [
      "Low\u2011level increase in gear mesh frequency amplitude for the ISS gear",
      "Presence of sidebands with low severity rating"
    ],
    "recommended_actions": [
      "Monitor the ISS gear for progression of the defect",
      "Consider targeted inspection or re\u2011conditioning if severity increases"
    ]
  },
  "fm_4": {
    "name": "ISS upwind bearing inner\u2011race failure and misalignment",
    "description": "Inner\u2011race defect and possible misalignment in the upwind bearing of the intermediate\u2011speed shaft.",
    "symptoms": [
      "Medium severity bearing\u2011related frequency peaks (BPFO/BPFI) with uneven sideband amplitudes",
      "Detected sideband asymmetry indicating misalignment"
    ],
    "recommended_actions": [
      "Inspect the upwind bearing for inner\u2011race damage",
      "Replace the bearing and correct any shaft misalignment"
    ]
  },
  "fm_5": {
    "name": "ISS downwind bearing outer\u2011race failure",
    "description": "Outer\u2011race defect in the downwind bearing of the intermediate\u2011speed shaft, identified as a high\u2011severity fault.",
    "symptoms": [
      "High severity BPFO/BPFI peaks with strong sideband activity",
      "Significant amplitude increase in bearing defect frequencies"
    ],
    "recommended_actions": [
      "Replace the downwind bearing on the ISS shaft",
      "Verify proper bearing preload and alignment after replacement"
    ]
  },
  "FM_CREEP": {
    "name": "Creep",
    "description": "Outer ring creep caused by unbalanced loads on the shaft, leading to distortion of bearing rings and increased noise and heat.",
    "symptoms": [
      "Increased noise levels",
      "Elevated temperature",
      "Poor positioning of the bearing"
    ],
    "recommended_actions": [
      "Eliminate the source of the unbalance",
      "Rebalance the machine"
    ]
  },
  "FM_FALSE_BRINNELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions at rolling element spacing caused by micromovements, vibrations, or standstill conditions, often accompanied by rust at the bottom of the depressions.",
    "symptoms": [
      "Depressions at rolling element spacing",
      "Possible rust at the bottom of depressions",
      "Surface appears reddish\u2011brown (grease lubricated) or shiny (oil lubricated)"
    ],
    "recommended_actions": [
      "Reduce vibration and avoid prolonged standstill",
      "Ensure proper mounting and perpendicularity of shaft/housing shoulders",
      "Improve sealing to limit moisture ingress"
    ]
  },
  "FM_FRETTING_CORROSION": {
    "name": "Fretting Corrosion",
    "des
```

## File: `gear_failures.json`

_The source document details multiple bearing failure modes, including current leakage erosion (L3726-L3735), excessive current erosion (L3311-L3318), plastic deformation (L2960-L2965), indentations from particles (L2960-L2965 and L3389-L3395), and abrasive wear (L3156-L3164). These descriptions provide the factual basis for the added failure mode entries._

### merge `failure_modes` (+ ['current_leakage_erosion', 'excessive_current_erosion', 'plastic_deformation', 'indentations_from_particles', 'abrasive_wear'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_1": {
    "name": "HSS pinion gear tooth failure",
    "description": "Gear tooth failure on the high\u2011speed\u2011shaft (HSS) pinion identified as a high\u2011severity defect.",
    "symptoms": [
      "High severity vibration amplitude at the HSS pinion gear mesh frequency",
      "Prominent sidebands around the gear mesh frequency"
    ],
    "recommended_actions": [
      "Inspect the HSS pinion gear for pitting or cracking",
      "Replace or re\u2011machine the damaged gear as required"
    ]
  },
  "fm_2": {
    "name": "HSS downwind bearing outer\u2011race failure and misalignment",
    "description": "Outer\u2011race defect and possible misalignment in the downwind bearing of the high\u2011speed shaft.",
    "symptoms": [
      "High severity bearing\u2011related frequency peaks (BPFO, BPFI) and asymmetric sidebands",
      "Amplitude of the second harmonic of BPFO (\u2248172\u202fHz) markedly higher than the fundamental"
    ],
    "recommended_actions": [
      "Perform bearing vibration analysis to confirm outer\u2011race damage",
      "Replace the downwind bearing and verify proper alignment"
    ]
  },
  "fm_3": {
    "name": "ISS gear early\u2011stage failure",
    "description": "Early\u2011stage fault on the intermediate\u2011speed (ISS) gear, observed as a low\u2011severity defect.",
    "symptoms": [
      "Low\u2011level increase in gear mesh frequency amplitude for the ISS gear",
      "Presence of sidebands with low severity rating"
    ],
    "recommended_actions": [
      "Monitor the ISS gear for progression of the defect",
      "Consider targeted inspection or re\u2011conditioning if severity increases"
    ]
  },
  "fm_4": {
    "name": "ISS upwind bearing inner\u2011race failure and misalignment",
    "description": "Inner\u2011race defect and possible misalignment in the upwind bearing of the intermediate\u2011speed shaft.",
    "symptoms": [
      "Medium severity bearing\u2011related frequency peaks (BPFO/BPFI) with uneven sideband amplitudes",
      "Detected sideband asymmetry indicating misalignment"
    ],
    "recommended_actions": [
      "Inspect the upwind bearing for inner\u2011race damage",
      "Replace the bearing and correct any shaft misalignment"
    ]
  },
  "fm_5": {
    "name": "ISS downwind bearing outer\u2011race failure",
    "description": "Outer\u2011race defect in the downwind bearing of the intermediate\u2011speed shaft, identified as a high\u2011severity fault.",
    "symptoms": [
      "High severity BPFO/BPFI peaks with strong sideband activity",
      "Significant amplitude increase in bearing defect frequencies"
    ],
    "recommended_actions": [
      "Replace the downwind bearing on the ISS shaft",
      "Verify proper bearing preload and alignment after replacement"
    ]
  },
  "FM_CREEP": {
    "name": "Creep",
    "description": "Outer ring creep caused by unbalanced loads on the shaft, leading to distortion of bearing rings and increased noise and heat.",
    "symptoms": [
      "Increased noise levels",
      "Elevated temperature",
      "Poor positioning of the bearing"
    ],
    "recommended_actions": [
      "Eliminate the source of the unbalance",
      "Rebalance the machine"
    ]
  },
  "FM_FALSE_BRINNELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions at rolling element spacing caused by micromovements, vibrations, or standstill conditions, often accompanied by rust at the bottom of the depressions.",
    "symptoms": [
      "Depressions at rolling element spacing",
      "Possible rust at the bottom of depressions",
      "Surface appears reddish\u2011brown (grease lubricated) or shiny (oil lubricated)"
    ],
    "recommended_actions": [
      "Reduce vibration and avoid prolonged standstill",
      "Ensure proper mounting and perpendicularity of shaft/housing shoulders",
      "Improve sealing to limit moisture ingress"
    ]
  },
  "FM_FRETTING_CORROSION": {
    "name": "Fretting Corrosion",
    "des
```

## File: `sources_bibliography.json`

_The source document (bearing damage and failure analysis.pdf) provides a detailed glossary of bearing damage mechanisms (e.g., Peeling L4633‑L4636, Pitting L4640‑L4646, Plastic Deformation L4648‑L4651, Scoring L4722‑L4728, Spalling L4765‑L4771, Wear L4814‑L4819, White Etching Cracks L4821‑L4828). These entries have been added as new failure modes with descriptions, symptoms, and recommended actions, and the document itself is recorded in the bibliography._

### merge `sources` (+ ['bearing_damage_and_failure_analysis_2025'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `gear_failures.json`

_The source document (bearing damage and failure analysis.pdf) provides a detailed glossary of bearing damage mechanisms (e.g., Peeling L4633‑L4636, Pitting L4640‑L4646, Plastic Deformation L4648‑L4651, Scoring L4722‑L4728, Spalling L4765‑L4771, Wear L4814‑L4819, White Etching Cracks L4821‑L4828). These entries have been added as new failure modes with descriptions, symptoms, and recommended actions, and the document itself is recorded in the bibliography._

### merge `failure_modes` (+ ['peeling', 'pitting', 'plastic_deformation', 'scoring', 'spalling', 'wear', 'white_etching_cracks'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_1": {
    "name": "HSS pinion gear tooth failure",
    "description": "Gear tooth failure on the high\u2011speed\u2011shaft (HSS) pinion identified as a high\u2011severity defect.",
    "symptoms": [
      "High severity vibration amplitude at the HSS pinion gear mesh frequency",
      "Prominent sidebands around the gear mesh frequency"
    ],
    "recommended_actions": [
      "Inspect the HSS pinion gear for pitting or cracking",
      "Replace or re\u2011machine the damaged gear as required"
    ]
  },
  "fm_2": {
    "name": "HSS downwind bearing outer\u2011race failure and misalignment",
    "description": "Outer\u2011race defect and possible misalignment in the downwind bearing of the high\u2011speed shaft.",
    "symptoms": [
      "High severity bearing\u2011related frequency peaks (BPFO, BPFI) and asymmetric sidebands",
      "Amplitude of the second harmonic of BPFO (\u2248172\u202fHz) markedly higher than the fundamental"
    ],
    "recommended_actions": [
      "Perform bearing vibration analysis to confirm outer\u2011race damage",
      "Replace the downwind bearing and verify proper alignment"
    ]
  },
  "fm_3": {
    "name": "ISS gear early\u2011stage failure",
    "description": "Early\u2011stage fault on the intermediate\u2011speed (ISS) gear, observed as a low\u2011severity defect.",
    "symptoms": [
      "Low\u2011level increase in gear mesh frequency amplitude for the ISS gear",
      "Presence of sidebands with low severity rating"
    ],
    "recommended_actions": [
      "Monitor the ISS gear for progression of the defect",
      "Consider targeted inspection or re\u2011conditioning if severity increases"
    ]
  },
  "fm_4": {
    "name": "ISS upwind bearing inner\u2011race failure and misalignment",
    "description": "Inner\u2011race defect and possible misalignment in the upwind bearing of the intermediate\u2011speed shaft.",
    "symptoms": [
      "Medium severity bearing\u2011related frequency peaks (BPFO/BPFI) with uneven sideband amplitudes",
      "Detected sideband asymmetry indicating misalignment"
    ],
    "recommended_actions": [
      "Inspect the upwind bearing for inner\u2011race damage",
      "Replace the bearing and correct any shaft misalignment"
    ]
  },
  "fm_5": {
    "name": "ISS downwind bearing outer\u2011race failure",
    "description": "Outer\u2011race defect in the downwind bearing of the intermediate\u2011speed shaft, identified as a high\u2011severity fault.",
    "symptoms": [
      "High severity BPFO/BPFI peaks with strong sideband activity",
      "Significant amplitude increase in bearing defect frequencies"
    ],
    "recommended_actions": [
      "Replace the downwind bearing on the ISS shaft",
      "Verify proper bearing preload and alignment after replacement"
    ]
  },
  "FM_CREEP": {
    "name": "Creep",
    "description": "Outer ring creep caused by unbalanced loads on the shaft, leading to distortion of bearing rings and increased noise and heat.",
    "symptoms": [
      "Increased noise levels",
      "Elevated temperature",
      "Poor positioning of the bearing"
    ],
    "recommended_actions": [
      "Eliminate the source of the unbalance",
      "Rebalance the machine"
    ]
  },
  "FM_FALSE_BRINNELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions at rolling element spacing caused by micromovements, vibrations, or standstill conditions, often accompanied by rust at the bottom of the depressions.",
    "symptoms": [
      "Depressions at rolling element spacing",
      "Possible rust at the bottom of depressions",
      "Surface appears reddish\u2011brown (grease lubricated) or shiny (oil lubricated)"
    ],
    "recommended_actions": [
      "Reduce vibration and avoid prolonged standstill",
      "Ensure proper mounting and perpendicularity of shaft/housing shoulders",
      "Improve sealing to limit moisture ingress"
    ]
  },
  "FM_FRETTING_CORROSION": {
    "name": "Fretting Corrosion",
    "des
```

## File: `hypothesis_rules.json`

_The case study (L224-L227) reports bearing characteristic frequencies RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, and FTF 2.4 Hz observed in the envelope spectrum, supporting the addition of a hypothesis rule for detecting bearing defects via envelope peaks._

### append to `hypothesis_rules`

```json
[
  {
    "id": "bearing_inner_race_peak_ims_upwind_1800",
    "failure_mode": "inner race spall",
    "component": "intermediate speed shaft upwind bearing",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope spectrum for AN6 shows a peak at 73\u202fHz corresponding to the inner\u2011race ball pass frequency (BPFI) of the intermediate speed shaft up\u2011wind bearing."
  },
  {
    "id": "bearing_inner_race_peak_hss_downwind_1800",
    "failure_mode": "inner race spall",
    "component": "high speed shaft downwind bearing",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN7"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope spectra for AN6 and AN7 show peaks at ~345\u202fHz matching the calculated BPFI of the high\u2011speed shaft down\u2011wind bearing."
  },
  {
    "id": "envelope_bearing_peak_detection",
    "failure_mode": "bearing_defect",
    "component": "bearing",
    "source_ids": [
      "envelope_analysis.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "peaks at bearing characteristic frequencies in envelope spectrum"
      ]
    },
    "note": "Envelope analysis reveals peaks at RPFO, BPFI, BSF, and FTF indicating bearing faults."
  },
  {
    "id": "ims_weak_signature_rule",
    "failure_mode": "intermediate_stage_gear_damage",
    "component": "intermediate_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "trend_analysis"
      ],
      "conditions": [
        "RMS screening normal"
      ]
    },
    "note": "Weak single-file vibration signatures on AN6 indicate IMS gear damage."
  },
  {
    "id": "high_speed_scuffing_rule",
    "failure_mode": "high_speed_stage_scuffing",
    "component": "high_speed_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7"
      ],
      "analyses": [
        "spectral_harmonic"
      ],
      "conditions": [
        "elevated_harmonic_near_660Hz"
      ]
    },
    "note": "Elevated gear mesh harmonics near 660\u202fHz on AN7 indicate HS\u2011ST scuffing."
  },
  {
    "id": "bearing_defect_envelope_rule",
    "failure_mode": "bearing_defect",
    "component": "high_speed_shaft",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "bearing_defect_implicated"
      ]
    },
    "note": "Envelope analysis on AN9 supports bearing defect discrimination (BPFI/BPFO)."
  }
]
```

## File: `sources_bibliography.json`

_The ISO 20816-1:2016 standard provides the foundational definitions of measurement types, positions, and frequency range considerations for vibration monitoring of rotating machinery (see L245‑L270). Adding this source to the bibliography enables future rule creation and reasoning that reference the standard's guidance on sensor placement and measurement methodology._

### merge `sources` (+ ['ISO-20816-1-2016'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `sources_bibliography.json`

_The provided ISO‑20816‑2‑2017 document discusses vibration displacement, bearing clearance, and includes a bibliography, but it does not contain any new gearbox geometry, sensor, bearing, frequency, or damage data. It is therefore added to the bibliography for future reference (see lines L890‑L995)._

### merge `sources` (+ ['ISO-20816-2-2017'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `sources_bibliography.json`

_ISO 20816‑3:2022 states that vibration with the same rms velocity in the 10 Hz to 1 000 Hz range can generally be considered of equal severity (L928‑L931) and explains why a constant‑velocity criterion becomes impractical at low and high frequencies due to displacement and acceleration effects (L937‑L945). These statements provide the theoretical basis for using rms velocity as a primary assessment parameter across the operating speed range of wind‑turbine gearboxes._

### merge `sources` (+ ['ISO-20816-3-2022'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `sources_bibliography.json`

_The document ISO‑20816‑4‑2018 is identified as the source of the standard for gas turbine vibration measurement (see L1‑L8 of the PDF). No specific gearbox geometry, sensor mapping, bearing catalog, or frequency data are present in the provided excerpt, so only a bibliography entry is added._

### merge `sources` (+ ['ISO-20816-4-2018'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `sources_bibliography.json`

_Derived from ISO-20816-4-2018.pdf_

### merge `sources` (+ ['ISO-20816-4-2018'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `sources_bibliography.json`

_The benchmark documentation describes weak IMS signatures on AN6 (L15), high‑speed scuffing harmonics near 660 Hz on AN7 and envelope evidence on AN9 (L19), and the need for multi‑sensor and trend analysis (L15‑L19)._

### merge `sources` (+ ['nrel_grc_benchmark'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `hypothesis_rules.json`

_The benchmark documentation describes weak IMS signatures on AN6 (L15), high‑speed scuffing harmonics near 660 Hz on AN7 and envelope evidence on AN9 (L19), and the need for multi‑sensor and trend analysis (L15‑L19)._

### append to `hypothesis_rules`

```json
[
  {
    "id": "bearing_inner_race_peak_ims_upwind_1800",
    "failure_mode": "inner race spall",
    "component": "intermediate speed shaft upwind bearing",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope spectrum for AN6 shows a peak at 73\u202fHz corresponding to the inner\u2011race ball pass frequency (BPFI) of the intermediate speed shaft up\u2011wind bearing."
  },
  {
    "id": "bearing_inner_race_peak_hss_downwind_1800",
    "failure_mode": "inner race spall",
    "component": "high speed shaft downwind bearing",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN7"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope spectra for AN6 and AN7 show peaks at ~345\u202fHz matching the calculated BPFI of the high\u2011speed shaft down\u2011wind bearing."
  },
  {
    "id": "envelope_bearing_peak_detection",
    "failure_mode": "bearing_defect",
    "component": "bearing",
    "source_ids": [
      "envelope_analysis.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "peaks at bearing characteristic frequencies in envelope spectrum"
      ]
    },
    "note": "Envelope analysis reveals peaks at RPFO, BPFI, BSF, and FTF indicating bearing faults."
  },
  {
    "id": "ims_weak_signature_rule",
    "failure_mode": "intermediate_stage_gear_damage",
    "component": "intermediate_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "trend_analysis"
      ],
      "conditions": [
        "RMS screening normal"
      ]
    },
    "note": "Weak single-file vibration signatures on AN6 indicate IMS gear damage."
  },
  {
    "id": "high_speed_scuffing_rule",
    "failure_mode": "high_speed_stage_scuffing",
    "component": "high_speed_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7"
      ],
      "analyses": [
        "spectral_harmonic"
      ],
      "conditions": [
        "elevated_harmonic_near_660Hz"
      ]
    },
    "note": "Elevated gear mesh harmonics near 660\u202fHz on AN7 indicate HS\u2011ST scuffing."
  },
  {
    "id": "bearing_defect_envelope_rule",
    "failure_mode": "bearing_defect",
    "component": "high_speed_shaft",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "bearing_defect_implicated"
      ]
    },
    "note": "Envelope analysis on AN9 supports bearing defect discrimination (BPFI/BPFO)."
  }
]
```

## File: `reasoning.json`

_The benchmark documentation describes weak IMS signatures on AN6 (L15), high‑speed scuffing harmonics near 660 Hz on AN7 and envelope evidence on AN9 (L19), and the need for multi‑sensor and trend analysis (L15‑L19)._

### merge `chains` (+ ['ims_weak_signature_rule', 'high_speed_scuffing_rule', 'bearing_defect_envelope_rule'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "R1": {
    "summary": "Sensor AN3 (ring\u2011gear radial) records vibration that, when processed with sideband energy ratio (SER), can reveal scuffing damage on the high\u2011speed gear set.",
    "steps": [
      {
        "kind": "observation",
        "text": "AN3 is a ring\u2011gear radial accelerometer (6\u202fo\u2019clock) (L780\u2011L782)."
      },
      {
        "kind": "observation",
        "text": "Sideband energy ratio is used for gear\u2011damage detection (L888\u2011L890)."
      },
      {
        "kind": "inference",
        "text": "If SER on AN3 exceeds a threshold, it indicates scuffing on the gear set (R1)."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 780,
        "line_end": 782,
        "excerpt": "AN3 Ring gear radial 6 o\u2019clock"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 888,
        "line_end": 890,
        "excerpt": "sideband distributions were used to estimate the gear meshing condition and a sideband energy ratio was used to qualitatively evaluate the gear damage."
      }
    ]
  },
  "R2": {
    "summary": "Acceleration envelope analysis on AN7 (HSS radial) reveals bearing\u2011related defects such as BPFI peaks, which correspond to fretting corrosion in the HSS down\u2011wind bearing.",
    "steps": [
      {
        "kind": "observation",
        "text": "AN7 is a high\u2011speed\u2011shaft radial accelerometer (L784\u2011L787)."
      },
      {
        "kind": "observation",
        "text": "Acceleration enveloping detection is applied for early bearing damage (L889\u2011L891)."
      },
      {
        "kind": "inference",
        "text": "Envelope peaks (BPFI) on AN7 indicate fretting corrosion in the HSS down\u2011wind bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 784,
        "line_end": 787,
        "excerpt": "AN7 HSS radial"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 889,
        "line_end": 891,
        "excerpt": "acceleration enveloping detection technique was used."
      }
    ]
  },
  "R3": {
    "summary": "Sensor AN6 (ISS radial) together with envelope analysis can detect overheating and fretting corrosion in the intermediate\u2011speed down\u2011wind bearing.",
    "steps": [
      {
        "kind": "observation",
        "text": "AN6 is an intermediate\u2011speed\u2011shaft radial accelerometer (L783\u2011L787)."
      },
      {
        "kind": "observation",
        "text": "Table\u202f2.5 lists overheating of HSS down\u2011wind bearings and fretting corrosion of ISS gear set (L832\u2011L839)."
      },
      {
        "kind": "inference",
        "text": "Envelope peaks on AN6 that match bearing defect frequencies point to overheating/fretting corrosion in the ISS down\u2011wind bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 783,
        "line_end": 787,
        "excerpt": "AN6 ISS radial"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 832,
        "line_end": 839,
        "excerpt": "ISS Gear Set Fretting Corrosion ... ISS Upwind Bearing Assembly damage ... Plastic deformation, Scuffing, False brinelling, Debris dents, Contact Corrosion"
      }
    ]
  },
  "bearing_inner_race_peak_ims_upwind_1800": {
    "summary": "The envelope analysis of sensor AN6 reveals a distinct spectral peak at 73\u202fHz, which matches the theoretical inner\u2011race ball pass frequency for the intermediate speed shaft up\u2011wind bearing, indicating an inner\u2011race spall fault.",
    "steps": [
      {
        "kind": "observation",
        "text": "Envelope spectrum for AN6 shows 
```

## File: `sources_bibliography.json`

_The source document states that the solution is "Ideal for 4MW+ gearboxes using journal bearings" (L5), confirming the applicability of journal bearings in the described wind turbine gearboxes._

### merge `sources` (+ ['oil_vibration_2026'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_1048981": {
    "filename": "1048981.pdf",
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study \u2013 Vibration Analysis",
    "authors": [
      "S. Sheng (Editor)"
    ],
    "year": 2012,
    "publisher": "National Renewable Energy Laboratory"
  },
  "1048981.pdf": {
    "title": "Review and Application of Methods and Algorithms in Wind Turbine Gearbox Fault Detection",
    "authors": [
      "David Siegel",
      "Wenyu Zhao",
      "Edzel Lapira",
      "Mohammed AbuAli",
      "Jay Lee"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "53062": {
    "title": "Gearbox Reliability Collaborative Gearbox 1 Failure Analysis Report",
    "authors": [
      "R. Errichello",
      "J. Muller"
    ],
    "year": 2012,
    "type": "report",
    "url": null,
    "notes": null
  },
  "GRCPhase1and2_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference"
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2025,
    "type": "report",
    "url": "",
    "notes": "SKF publication providing a comprehensive glossary of bearing damage mechanisms."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration by measurements on non-rotating parts \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Defines vibration evaluation criteria, including the use of rms velocity in the 10\u202fHz\u20131000\u202fHz range as a severity metric."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on non-rotating parts \u2013 Part 4: Guidelines for the application of vibration monitoring",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74971.html",
    "notes": "Standard defining vibration measurement and evaluation criteria for gas turbines."
  },
  "nrel_grc_benchmark": {
    "title": "NREL GRC Wind Turbine Gearbox Benchmark",
    "authors": [
      "NREL Gearbox Reliability Collaborative"
    ],
    "year": 2023,
    "type": "report"
  },
  "oil_vibration_2026": {
    "title": "Oil & Vibration Condition Monitoring for Wind Turbines",
    "authors": [
      "ONYX Insight"
    ],
    "year": 2026,
    "type": "report",
    "url": "https://onyxinsight.com/advanced-sensing/drivetrains/multi-data-oil/",
    "notes": "Marketing brochure describing integrated oil and vibration monitoring solutions for wind turbine gearboxes, highlighting compatibility with journal bearings."
  }
}
```

## File: `component_registry.json`

_The source PDF provides the gearbox overall ratio (81.49), individual gear ratios and teeth counts, sensor locations (AN3‑AN10) with their mounted components, bearing catalog identifiers and types, and the test operating point (main shaft 22.09 rpm, high‑speed shaft 1800 rpm) as well as the documented damage list (Table 5). These facts are used to populate the component registry, sensor locations, gearbox kinematics, bearing catalog, damage history and frequency reference sections._

### merge `stages` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage', 'low_speed_shaft'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "name": "Planetary Stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  }
}
```

### merge `sensor_registry` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "stage_primary": "planetary_stage",
    "component": "Ring gear"
  },
  "AN4": {
    "stage_primary": "planetary_stage",
    "component": "Ring gear"
  },
  "AN5": {
    "stage_primary": "low_speed_shaft",
    "component": "Low\u2011Speed Shaft"
  },
  "AN6": {
    "stage_primary": "intermediate_stage",
    "component": "Intermediate\u2011Speed Shaft"
  },
  "AN7": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft"
  },
  "AN8": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "High\u2011Speed Shaft downwind bearing"
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Planet carrier downwind"
  }
}
```

### merge `damage_locations` (+ ['damage_1', 'damage_2', 'damage_3', 'damage_4', 'damage_5', 'damage_6', 'damage_7'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "damage_1": {
    "component_id": "HS-ST gear set",
    "verified_failures": []
  },
  "damage_2": {
    "component_id": "HS-SH downwind bearings",
    "verified_failures": []
  },
  "damage_3": {
    "component_id": "IMS-ST gear set",
    "verified_failures": []
  },
  "damage_4": {
    "component_id": "IMS-SH upwind bearing",
    "verified_failures": []
  },
  "damage_5": {
    "component_id": "IMS-SH downwind bearings",
    "verified_failures": []
  },
  "damage_6": {
    "component_id": "Annulus/ring gear or sun pinion",
    "verified_failures": []
  },
  "damage_7": {
    "component_id": "Planet carrier upwind bearing",
    "verified_failures": []
  }
}
```

## File: `sensor_locations.json`

_The source PDF provides the gearbox overall ratio (81.49), individual gear ratios and teeth counts, sensor locations (AN3‑AN10) with their mounted components, bearing catalog identifiers and types, and the test operating point (main shaft 22.09 rpm, high‑speed shaft 1800 rpm) as well as the documented damage list (Table 5). These facts are used to populate the component registry, sensor locations, gearbox kinematics, bearing catalog, damage history and frequency reference sections._

### merge `sensors` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear radial 6 o\u2019clock",
    "direction": "radial"
  },
  "AN4": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear radial 12 o\u2019clock",
    "direction": "radial"
  },
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "LS\u2011SH radial",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "IMS\u2011SH radial",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "HS\u2011SH radial",
    "direction": "radial"
  },
  "AN8": {
    "location": "High\u2011Speed Shaft upwind bearing",
    "monitoring_region": "HS\u2011SH upwind bearing radial",
    "direction": "radial"
  },
  "AN9": {
    "location": "High\u2011Speed Shaft downwind bearing",
    "monitoring_region": "HS\u2011SH downwind bearing radial",
    "direction": "radial"
  },
  "AN10": {
    "location": "Planet carrier",
    "monitoring_region": "Carrier downwind radial",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ ['planetary_stage', 'low_speed_shaft', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "low_speed_shaft": [
    "AN5"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ]
}
```

## File: `gearbox_kinematics.json`

_The source PDF provides the gearbox overall ratio (81.49), individual gear ratios and teeth counts, sensor locations (AN3‑AN10) with their mounted components, bearing catalog identifiers and types, and the test operating point (main shaft 22.09 rpm, high‑speed shaft 1800 rpm) as well as the documented damage list (Table 5). These facts are used to populate the component registry, sensor locations, gearbox kinematics, bearing catalog, damage history and frequency reference sections._

### merge `operating_conditions` (+ ['main_shaft_rpm', 'high_speed_shaft_rpm'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "main_shaft_rpm": 22.09,
  "high_speed_shaft_rpm": 1800
}
```

### merge `gear_train` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "ratio": 5.71,
    "ring_gear_teeth": 99,
    "planet_gear_teeth": 39,
    "sun_pinion_teeth": 21
  },
  "intermediate_stage": {
    "ratio": 3.57,
    "gear_teeth": 82,
    "pinion_teeth": 23
  },
  "high_speed_stage": {
    "ratio": 4.0,
    "gear_teeth": 88,
    "pinion_teeth": 22
  }
}
```

### merge `sensor_to_stage_mapping` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": "planetary_stage",
  "AN4": "planetary_stage",
  "AN5": "low_speed_shaft",
  "AN6": "intermediate_stage",
  "AN7": "high_speed_stage",
  "AN8": "high_speed_stage",
  "AN9": "high_speed_stage",
  "AN10": "planetary_stage"
}
```

## File: `gearbox_structure.json`

_The source PDF provides the gearbox overall ratio (81.49), individual gear ratios and teeth counts, sensor locations (AN3‑AN10) with their mounted components, bearing catalog identifiers and types, and the test operating point (main shaft 22.09 rpm, high‑speed shaft 1800 rpm) as well as the documented damage list (Table 5). These facts are used to populate the component registry, sensor locations, gearbox kinematics, bearing catalog, damage history and frequency reference sections._

## File: `bearing_catalog.json`

_The source PDF provides the gearbox overall ratio (81.49), individual gear ratios and teeth counts, sensor locations (AN3‑AN10) with their mounted components, bearing catalog identifiers and types, and the test operating point (main shaft 22.09 rpm, high‑speed shaft 1800 rpm) as well as the documented damage list (Table 5). These facts are used to populate the component registry, sensor locations, gearbox kinematics, bearing catalog, damage history and frequency reference sections._

### merge `planet_carrier` (+ ['PLC-A', 'PLC-B'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "PLC-A": {
    "type": "fcCRB",
    "monitored_by_sensors": [
      "AN10"
    ]
  },
  "PLC-B": {
    "type": "fcCRB",
    "monitored_by_sensors": []
  }
}
```

### merge `low_speed_shaft` (+ ['LS-SH-A', 'LS-SH-B', 'LS-SH-C'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "LS-SH-A": {
    "type": "fcCRB",
    "monitored_by_sensors": []
  },
  "LS-SH-B": {
    "type": "TRB",
    "monitored_by_sensors": []
  },
  "LS-SH-C": {
    "type": "TRB",
    "monitored_by_sensors": []
  }
}
```

### merge `intermediate_shaft` (+ ['IMS-SH-A', 'IMS-SH-B', 'IMS-SH-C'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "IMS-SH-A": {
    "type": "CRB",
    "monitored_by_sensors": []
  },
  "IMS-SH-B": {
    "type": "TRB",
    "monitored_by_sensors": []
  },
  "IMS-SH-C": {
    "type": "TRB",
    "monitored_by_sensors": []
  }
}
```

### merge `high_speed_shaft` (+ ['HS-SH-A', 'HS-SH-B', 'HS-SH-C'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HS-SH-A": {
    "type": "CRB",
    "monitored_by_sensors": []
  },
  "HS-SH-B": {
    "type": "TRB",
    "monitored_by_sensors": []
  },
  "HS-SH-C": {
    "type": "TRB",
    "monitored_by_sensors": []
  }
}
```

## File: `gearbox_damage_history.json`

_The source PDF provides the gearbox overall ratio (81.49), individual gear ratios and teeth counts, sensor locations (AN3‑AN10) with their mounted components, bearing catalog identifiers and types, and the test operating point (main shaft 22.09 rpm, high‑speed shaft 1800 rpm) as well as the documented damage list (Table 5). These facts are used to populate the component registry, sensor locations, gearbox kinematics, bearing catalog, damage history and frequency reference sections._

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "hss_gear_set",
    "failure_modes": [
      "scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "hss_downwind_bearing",
    "failure_modes": [
      "overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "iss_gear_set",
    "failure_modes": [
      "fretting_corrosion",
      "scuffing",
      "polishing_wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 1,
    "component": "",
    "failure_modes": [],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 1,
    "component": "HSS pinion",
    "failure_modes": [
      "fm_1"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HSS downwind bearing",
    "failure_modes": [
      "fm_2"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "ISS gear",
    "failure_modes": [
      "fm_3"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "ISS upwind bearing",
    "failure_modes": [
      "fm_4"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "ISS downwind bearing",
    "failure_modes": [
      "fm_5"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 1,
    "component": "HS-ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HS-SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "IMS-ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "IMS-SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "IMS-SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 6,
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "damage_location_id": "damage_6"
  },
  {
    "damage_number": 7,
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "damage_location_id": "damage_7"
  }
]
```

## File: `data_loader_metadata.json`

_The source PDF provides the gearbox overall ratio (81.49), individual gear ratios and teeth counts, sensor locations (AN3‑AN10) with their mounted components, bearing catalog identifiers and types, and the test operating point (main shaft 22.09 rpm, high‑speed shaft 1800 rpm) as well as the documented damage list (Table 5). These facts are used to populate the component registry, sensor locations, gearbox kinematics, bearing catalog, damage history and frequency reference sections._

## File: `frequency_reference.json`

_The source PDF provides the gearbox overall ratio (81.49), individual gear ratios and teeth counts, sensor locations (AN3‑AN10) with their mounted components, bearing catalog identifiers and types, and the test operating point (main shaft 22.09 rpm, high‑speed shaft 1800 rpm) as well as the documented damage list (Table 5). These facts are used to populate the component registry, sensor locations, gearbox kinematics, bearing catalog, damage history and frequency reference sections._

### merge `operating_points` (+ ['primary'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "primary": {
    "id": "op_1800",
    "main_shaft_rpm": 22.09,
    "high_speed_shaft_rpm": 1800
  }
}
```

### append to `envelope_bands_hz`

```json
[]
```

## File: `analysis_tool_catalog.json`

_The source PDF provides the gearbox overall ratio (81.49), individual gear ratios and teeth counts, sensor locations (AN3‑AN10) with their mounted components, bearing catalog identifiers and types, and the test operating point (main shaft 22.09 rpm, high‑speed shaft 1800 rpm) as well as the documented damage list (Table 5). These facts are used to populate the component registry, sensor locations, gearbox kinematics, bearing catalog, damage history and frequency reference sections._

### merge `tools` (+ ['rms'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rms": {
    "id": "rms",
    "name": "Root Mean Square",
    "domain": "time_domain"
  }
}
```

### append to `screening_sequence`

```json
[]
```

## Publish

```bash
py -m src.gearbox_analyst knowledge publish --proposal 2026-06-23T12-19-02
```
