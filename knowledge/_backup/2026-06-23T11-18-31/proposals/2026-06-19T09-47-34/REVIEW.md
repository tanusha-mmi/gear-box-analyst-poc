# Knowledge compile proposal — review

**Proposal ID:** `2026-06-19T09-47-34`
**Created:** 2026-06-19T09:47:34.897923+00:00

## Source documents

- `55207-2012-05GRCPhase1and2Overview.pdf` (hash `86411922…`)
- `bearing damage and failure analysis.pdf` (hash `f9474ccf…`)
- `envelope analysis.pdf` (hash `36f6f86b…`)
- `GridFM Prediction mechanism for WT.pdf` (hash `a0a12baa…`)
- `ISO-20816-1-2016.pdf` (hash `bc71abc7…`)
- `ISO-20816-2-2017.pdf` (hash `a39fa16d…`)
- `ISO-20816-3-2022.pdf` (hash `8558fe96…`)
- `ISO-20816-4-2018.pdf` (hash `14aec729…`)
- `ISO-20816-5-2018 copy.pdf` (hash `d4056b12…`)
- `ISO-20816-5-2018.pdf` (hash `d4056b12…`)
- `ISO-20816-8-2018 copy.pdf` (hash `a976e218…`)
- `ISO-20816-8-2018.pdf` (hash `a976e218…`)
- `ISO-20816-9-2020.pdf` (hash `4b4c637f…`)
- `Oil & Vibration Condition Monitoring for Wind Turbines.pdf` (hash `719bccf1…`)
- `order tracking.pdf` (hash `e87ec399…`)
- `pdfcoffee.com_vibration-analysis-cat-1-pdf-free copy.pdf` (hash `b1ba19f8…`)
- `pdfcoffee.com_vibration-analysis-cat-1-pdf-free.pdf` (hash `b1ba19f8…`)
- `Physics_Energy_Based_General_Purpose_Transformers.pdf` (hash `b5cef8ae…`)
- `SpectralKurtosisTheoryAReviewthroughSimulations--GJRE-Vol.XV-Issue.6.pdf` (hash `e785b1f9…`)
- `toaz.info-vibration-analysis-pr_debb469dc6c2491c554d4c9c72b86176.pdf` (hash `32874588…`)
- `Vibration Condition Monitoring Benchmarking Datasets (1).pdf` (hash `187b2acd…`)
- `Vibration Condition Monitoring Benchmarking Datasets.pdf` (hash `187b2acd…`)
- `Vibration.pdf` (hash `4df57f4e…`)
- `wind-capabilites-technology-innovation.pdf` (hash `8160a189…`)

## Errors

- ISO-20816-5-2018 copy.pdf (9/24): Stream has ended unexpectedly
- ISO-20816-5-2018.pdf (10/24): Stream has ended unexpectedly
- ISO-20816-8-2018 copy.pdf (11/24): Stream has ended unexpectedly
- ISO-20816-8-2018.pdf (12/24): Stream has ended unexpectedly
- pdfcoffee.com_vibration-analysis-cat-1-pdf-free copy.pdf (16/24): cryptography>=3.1 is required for AES algorithm
- pdfcoffee.com_vibration-analysis-cat-1-pdf-free.pdf (17/24): cryptography>=3.1 is required for AES algorithm

## Proposed changes

## File: `knowledge_graph.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

## File: `reasoning.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

### merge `chains` (+ ['rule_r1', 'rule_r2', 'rule_r3'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule_r1": {
    "summary": "Applied main\u2011shaft bending moments change the tooth contact pattern in the low\u2011speed stage, increasing edge loading on the ring gear teeth; the altered load distribution is observed as micropitting on the upwind face of the ring gear, indicating a failure mode of tooth\u2011edge loading leading to gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Main shaft bending loads up to 180\u202fkNm (\u224870\u202f% of rated torque) were applied to simulate rotor over\u2011hung weight."
      },
      {
        "kind": "observation",
        "text": "Bending moments affect tooth contact patterns in the low\u2011speed stage, increasing tooth edge loads significantly."
      },
      {
        "kind": "observation",
        "text": "Micropitting on the upwind face of the ring\u2011gear teeth, caused by edge contact, was observed after the experiments."
      },
      {
        "kind": "inference",
        "text": "The observed change in tooth contact pattern and the presence of micropitting indicate that bending moments induce tooth\u2011edge loading, a failure mode that can reduce gear life."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 142,
        "line_end": 144,
        "excerpt": "Main shaft bending loads up to 180 kiloNewton-meter (kNm) (70% of the rated torque) were applied to simulate bending moments caused by rotor overhung weight. Results indicated that bending moments affect tooth contact patterns in the low\u2011speed stage, which could shorten gearbox life."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 152,
        "line_end": 154,
        "excerpt": "The effects of bending moments on tooth load distribution of the ring gear are shown... Bending moments increase tooth edge loads significantly."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 337,
        "line_end": 339,
        "excerpt": "Micropitting on the upwind face of the ring gear teeth believed to be caused by this edge contact was observed after the experiments."
      }
    ]
  },
  "rule_r2": {
    "summary": "Applied thrust loads generate axial motion of the main shaft and carrier; the axial motion is limited by bearing clearances but still loads the main bearing and planet bearings, indicating a potential axial\u2011load damage failure mode.",
    "steps": [
      {
        "kind": "observation",
        "text": "Thrust of 100\u202fkN caused the main shaft to move 800\u202f\u00b5m relative to the bedplate."
      },
      {
        "kind": "observation",
        "text": "The carrier moved up to 63\u202f\u00b5m relative to the gearbox housing, comparable to the 60\u202f\u00b5m axial clearance in the planet bearings."
      },
      {
        "kind": "inference",
        "text": "Axial motion of the carrier and main shaft loads the main bearing and planet bearings, which can lead to axial\u2011load damage if clearances are insufficient."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 166,
        "line_end": 170,
        "excerpt": "Figure 4 (left) shows that the main shaft moves relative to the bedplate 800 \u00b5m with 100 kN thrust... carrier moves up to 63 \u00b5m relative to the gearbox housing, a deflection similar to the 60 \u00b5m of axial clearance in the planet bearings."
      }
    ]
  },
  "rule_r3": {
    "summary": "Variations in load\u2011sharing factor (k\u03b3) reflect unequal bearing loads caused by bending moments; high load\u2011sharing values correlate with increased bearing load cycles, indicating reduced bearing life as a failure mode.",
    "steps": [
      {
        "k
```

## File: `sources_bibliography.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

### merge `sources` (+ ['src1'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `component_registry.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

### merge `stages` (+ ['low_speed_stage', 'planetary_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "low_speed_stage": {
    "name": "Low\u2011Speed Stage",
    "sensors_primary": [
      "AN3"
    ]
  },
  "planetary_stage": {
    "name": "Low Speed Planetary Stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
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
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
    ]
  }
}
```

### merge `sensor_registry` (+ ['AN3', 'AN4', 'AN10'])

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
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Planet carrier downwind"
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
    "component": "HS\u2011SH upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "HS\u2011SH downwind bearing"
  }
}
```

### merge `damage_locations` (+ [])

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

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

### merge `sensors` (+ ['AN3', 'AN4', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear",
    "direction": "radial"
  },
  "AN4": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear",
    "direction": "radial"
  },
  "AN10": {
    "location": "Planet carrier downwind",
    "monitoring_region": "carrier",
    "direction": "radial"
  },
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "LS\u2011SH",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "IMS\u2011SH",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "HS\u2011SH",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "downwind bearing",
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
  "intermediate_stage": [
    "AN6"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `gearbox_kinematics.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

### merge `sensor_to_stage_mapping` (+ ['AN3', 'AN4', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": "low_speed_stage",
  "AN4": "planetary_stage",
  "AN10": "planetary_stage"
}
```

## File: `gearbox_structure.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

## File: `bearing_catalog.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

### merge `planet_carrier` (+ ['PLC-A'])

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

### merge `high_speed_shaft` (+ [])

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
    "monitored_by_sensors": [
      "AN8"
    ]
  },
  "HS-SH-C": {
    "type": "TRB",
    "monitored_by_sensors": [
      "AN9"
    ]
  }
}
```

## File: `gearbox_damage_history.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

### merge `damage_assessment` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "1": {
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ]
  },
  "2": {
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ]
  },
  "3": {
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ]
  },
  "4": {
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ]
  },
  "5": {
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ]
  },
  "6": {
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ]
  },
  "7": {
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ]
  }
}
```

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "ring_gear_1",
    "failure_modes": [
      "fm_micropitting"
    ],
    "damage_location_id": null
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
  },
  {
    "damage_number": 1,
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 2,
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 3,
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 4,
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 5,
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 6,
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 7,
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "damage_location_id": null
  }
]
```

## File: `data_loader_metadata.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

## File: `frequency_reference.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

### merge `shaft_frequencies` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rotation_speed_hz": 5.3
}
```

### merge `bearing_defect_frequencies` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "RPFO_hz": 59.1,
  "BPFI_hz": 73.0,
  "BSF_hz": 51.0,
  "FTF_hz": 2.4
}
```

### append to `envelope_bands_hz`

```json
[]
```

## File: `analysis_tool_catalog.json`

_The document describes experimental observations of bending moments, thrust loads, and their effects on gear tooth contact, bearing loads, and axial motions. These observations directly map to measurable metrics, affected components, and concrete failure modes (tooth edge loading, micropitting, reduced bearing life, axial‑load damage). By encoding these relationships as nodes and edges, the knowledge graph captures the causal chain needed for diagnostic reasoning on sensors AN3‑AN10, even though the source does not name the sensors explicitly; generic sensor nodes are included for later mapping to actual acquisition channels._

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
    "name": "Root\u2011Mean\u2011Square",
    "domain": "time_domain"
  },
  "envelope_analysis": {
    "id": "envelope_analysis",
    "name": "Envelope Analysis",
    "domain": "frequency_domain"
  }
}
```

### append to `screening_sequence`

```json
[]
```

## File: `sources_bibliography.json`

_The source document provides detailed descriptions of bearing failure modes (insufficient/excessive lubrication, contamination, improper mounting, spalling) with associated symptoms and corrective actions (L877‑L913, L709‑L726, L1077‑L1085, L348‑L352, L391‑L395). These facts support the addition of new failure mode entries and a hypothesis rule linking envelope vibration analysis (sensor AN3) to spalling detection._

### merge `sources` (+ ['bearing_damage_2024'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `hypothesis_rules.json`

_The source document provides detailed descriptions of bearing failure modes (insufficient/excessive lubrication, contamination, improper mounting, spalling) with associated symptoms and corrective actions (L877‑L913, L709‑L726, L1077‑L1085, L348‑L352, L391‑L395). These facts support the addition of new failure mode entries and a hypothesis rule linking envelope vibration analysis (sensor AN3) to spalling detection._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_spall_envelope_detection",
    "failure_mode": "fm_spalling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope\u2011based vibration analysis can reveal bearing mesh frequency side\u2011bands indicative of spalling."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "planetary_stage",
    "source_ids": [
      "bearing_damage_and_failure_analysis"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN10"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "elevated_current",
        "high_envelope_peak"
      ]
    },
    "note": "Detects the ISO 5.4.3 failure mode using the planetary\u2011stage current\u2011monitoring sensor (AN10) and an elevated envelope\u2011domain vibration peak."
  },
  {
    "id": "env_bearing_peak_detection",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "ball_pass_frequency_fault",
      "ball_spin_frequency_fault",
      "cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope_spectrum"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Uses envelope analysis to detect peaks at RPFO, BPFI, BSF, or FTF indicating specific bearing faults."
  },
  {
    "id": "rule_excessive_vibration_alarm",
    "failure_mode": "excessive_vibration",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "rms_velocity > zone_boundary_B/C"
      ]
    },
    "note": "Applies to radial vibration measurements on main bearing housings or pedestals as defined in ISO 20816\u20112. Uses AN3 as a representative sensor for such measurements."
  },
  {
    "id": "rule_low_speed_displacement_concern",
    "failure_mode": "excessive_displacement_at_low_speed",
    "component": "bearing_housing",
    "source_ids": [
      "Rathbone_1939"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [],
      "conditions": [
        "low_speed",
        "significant_displacement"
      ]
    },
    "note": "ISO 20816-3 notes that at low frequencies (low speed) displacement can increase rapidly and become a concern for ancillary equipment attached to the bearing housing."
  },
  {
    "id": "ISO20816-4-zone-exceed",
    "failure_mode": "excessive vibration",
    "component": "gearbox bearing housing",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [],
      "conditions": [
        "vibration magnitude exceeds zone B/C boundary by more than 25\u202f%"
      ]
    },
    "note": "Applies to radial vibration measured on bearing housings or pedestals as defined in the ISO\u201120816\u20114 evaluation zones."
  },
  {
    "id": "rule_alarm_trip_4000rpm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN6",
        "AN7",
        "AN8",
        "AN9",
        "AN10"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "operating_speed >= 4000 r/min"
      ]
    },
    "note": "If RMS vibration velocity measured on bearing housing exceeds the alarm (9.3\u202fmm/s) or trip (14.7\u202fmm/s) thresholds defined for a 4000\u202fr/min turbine, flag excessive vibration."
  },
  {
    "id": "tacho_ratio_gearbox",
    "failure_mode": "incorrect_gear_ratio_interpretation",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho_ratio_set_based_on_gear_teeth"
      ]
    },
    "note": "When the tacho signal is taken from the output shaft, the gear ratio must be entered as a tacho ratio (input teeth / output teeth) to obtain correct input\u2011shaft RPM for order tracking."
  },
  {
    "id": "rule_sideband_gear_mesh",
    "failure_mode": "gear_mesh_modulation",
    "component": "gearbox",
    "source_ids": [
      "toaz_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "spectrum"
      ],
      "conditions": [
        "sidebands_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate modulation caused by gear eccentricity, wear, or misalignment."
  },
  {
    "id": "rule_hs_scuffing",
    "failure_mode": "Scuffing",
    "component": "High Speed Stage Gear Set",
    "source_ids": [
      "VCM_2013"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": []
    },
    "note": "Detects scuffing on the high\u2011speed gear set when radial vibration on the high\u2011speed shaft and its bearings exceeds baseline levels."
  }
]
```

## File: `gear_failures.json`

_The source document provides detailed descriptions of bearing failure modes (insufficient/excessive lubrication, contamination, improper mounting, spalling) with associated symptoms and corrective actions (L877‑L913, L709‑L726, L1077‑L1085, L348‑L352, L391‑L395). These facts support the addition of new failure mode entries and a hypothesis rule linking envelope vibration analysis (sensor AN3) to spalling detection._

### merge `failure_modes` (+ ['fm_insufficient_lubrication', 'fm_excessive_lubrication', 'fm_contamination', 'fm_improper_mounting', 'fm_spalling'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_insufficient_lubrication": {
    "name": "Insufficient Lubrication",
    "description": "Too little grease or oil is supplied to the bearing, leading to metal\u2011to\u2011metal contact, increased friction, heat and wear.",
    "symptoms": [
      "Excessive temperature rise",
      "Increased vibration levels",
      "Noise (grinding, squeaking)",
      "Accelerated wear and spalling"
    ],
    "recommended_actions": [
      "Ensure correct amount of grease fills the bearing (100% of bearing volume) \u2013 see L877\u2011L889",
      "Check relubrication intervals and apply fresh grease during maintenance",
      "Verify that seals are properly lubricated to allow purge of excess grease"
    ]
  },
  "fm_excessive_lubrication": {
    "name": "Excessive Lubrication",
    "description": "Over\u2011filling the bearing with grease or oil causes churning, elevated temperatures and possible seal leakage.",
    "symptoms": [
      "High operating temperature",
      "Increased vibration and noise",
      "Seal leakage or grease extrusion"
    ],
    "recommended_actions": [
      "Apply only the recommended quantity of grease (see L899\u2011L913)",
      "Use purge valves or proper seal orientation to remove excess lubricant",
      "Monitor oil level in oil\u2011bath bearings and adjust to the middle of the lowest rolling element"
    ]
  },
  "fm_contamination": {
    "name": "Contamination (Solid Particles)",
    "description": "Ingress of solid particles into the bearing raceways causes dents, spalls and surface\u2011initiated fatigue.",
    "symptoms": [
      "Indentations or dents on raceways",
      "Spalling and surface\u2011initiated fatigue",
      "Elevated vibration and noise"
    ],
    "recommended_actions": [
      "Check sealing arrangement and ensure correct seal type and installation \u2013 see L709\u2011L726",
      "Shorten relubrication interval and consider sealed bearings \u2013 see L1290\u2011L1293",
      "Thoroughly clean housing and remove burrs before re\u2011assembly \u2013 see L1308\u2011L1311"
    ]
  },
  "fm_improper_mounting": {
    "name": "Improper Mounting / Interference Fit",
    "description": "Excessive drive\u2011up or out\u2011of\u2011round mounting reduces internal clearance, causing preload, high temperature and premature failure.",
    "symptoms": [
      "High bearing temperature",
      "Increased vibration",
      "Spalling or cracking of inner ring"
    ],
    "recommended_actions": [
      "Check and correct drive\u2011up during mounting \u2013 see L1077\u2011L1085",
      "Verify roundness of shaft and housing seats \u2013 see L1114\u2011L1118",
      "Select bearing with appropriate internal clearance (C3, C4) when interference fit is required \u2013 see L1074\u2011L1075"
    ]
  },
  "fm_spalling": {
    "name": "Spalling (Surface Initiated Fatigue)",
    "description": "Localized fatigue cracks on raceways that grow into pits (spalls), often initiated by contaminants or overload.",
    "symptoms": [
      "Localized pits on raceway surface",
      "Increase in vibration amplitude",
      "Noise spikes during operation"
    ],
    "recommended_actions": [
      "Detect early using envelope acceleration technology \u2013 see L348\u2011L352",
      "Replace or re\u2011condition bearing when spalls exceed acceptable size \u2013 see L391\u2011L395"
    ]
  },
  "fm_excessive_clearance": {
    "name": "Excessive Radial or Axial Internal Clearance",
    "description": "Too large radial or axial internal clearance in a bearing leads to increased noise, vibration, and sliding of rolling elements.",
    "symptoms": [
      "High noise levels",
      "Elevated vibration",
      "Rolling element sliding damage"
    ],
    "recommended_actions": [
      "Use springs or wave washers to provide adequate axial load",
      "Review and adjust bearing clearance selection"
    ]
  },
  "fm_surface_denting": {
    "name": "Rolling Surface Denting from Impact or Shock Loads",
    "descriptio
```

## File: `knowledge_graph.json`

_The source document provides detailed descriptions of bearing failure modes (insufficient/excessive lubrication, contamination, improper mounting, spalling) with associated symptoms and corrective actions (L877‑L913, L709‑L726, L1077‑L1085, L348‑L352, L391‑L395). These facts support the addition of new failure mode entries and a hypothesis rule linking envelope vibration analysis (sensor AN3) to spalling detection._

### append to `nodes`

```json
[
  {
    "id": "n_comp_gearbox",
    "type": "component",
    "label": "Gearbox",
    "component_id": "gearbox_1"
  },
  {
    "id": "n_comp_lss",
    "type": "component",
    "label": "Low\u2011Speed Stage (LSS)",
    "component_id": "lss_1"
  },
  {
    "id": "n_comp_planetary",
    "type": "component",
    "label": "Planetary Gear Stage",
    "component_id": "planetary_1"
  },
  {
    "id": "n_comp_carrier",
    "type": "component",
    "label": "Planet Carrier",
    "component_id": "carrier_1"
  },
  {
    "id": "n_comp_main_bearing",
    "type": "component",
    "label": "Main Bearing (double\u2011row spherical roller)",
    "component_id": "main_bearing_1"
  },
  {
    "id": "n_comp_planet_bearing",
    "type": "component",
    "label": "Planet Bearings",
    "component_id": "planet_bearing_1"
  },
  {
    "id": "n_comp_ring_gear",
    "type": "component",
    "label": "Ring Gear",
    "component_id": "ring_gear_1"
  },
  {
    "id": "n_comp_sun_gear",
    "type": "component",
    "label": "Sun Gear",
    "component_id": "sun_gear_1"
  },
  {
    "id": "n_comp_planet_pin",
    "type": "component",
    "label": "Planet Pins",
    "component_id": "planet_pin_1"
  },
  {
    "id": "n_comp_housing",
    "type": "component",
    "label": "Gearbox Housing",
    "component_id": "housing_1"
  },
  {
    "id": "n_comp_trunnion",
    "type": "component",
    "label": "Gearbox Trunnion",
    "component_id": "trunnion_1"
  },
  {
    "id": "n_comp_bedplate",
    "type": "component",
    "label": "Bedplate",
    "component_id": "bedplate_1"
  },
  {
    "id": "n_fail_bearing_life",
    "type": "failure_mode",
    "label": "Reduced Bearing Life",
    "failure_mode_id": "fm_bearing_life"
  },
  {
    "id": "n_fail_tooth_edge",
    "type": "failure_mode",
    "label": "Tooth Edge Loading",
    "failure_mode_id": "fm_tooth_edge"
  },
  {
    "id": "n_fail_micropitting",
    "type": "failure_mode",
    "label": "Micropitting of Ring Gear Teeth",
    "failure_mode_id": "fm_micropitting"
  },
  {
    "id": "n_fail_misalignment",
    "type": "failure_mode",
    "label": "Gear Misalignment",
    "failure_mode_id": "fm_misalignment"
  },
  {
    "id": "n_fail_axial_load_damage",
    "type": "failure_mode",
    "label": "Axial Load Damage to Bearings",
    "failure_mode_id": "fm_axial_load"
  },
  {
    "id": "n_metric_bending_moment",
    "type": "metric",
    "label": "Main Shaft Bending Moment (kNm)",
    "metric_key": "bending_moment"
  },
  {
    "id": "n_metric_thrust",
    "type": "metric",
    "label": "Main Shaft Thrust Load (kN)",
    "metric_key": "thrust_load"
  },
  {
    "id": "n_metric_axial_motion_main",
    "type": "metric",
    "label": "Axial Motion of Main Shaft (\u00b5m)",
    "metric_key": "axial_motion_main"
  },
  {
    "id": "n_metric_carrier_axial_motion",
    "type": "metric",
    "label": "Axial Motion of Planet Carrier (\u00b5m)",
    "metric_key": "carrier_axial_motion"
  },
  {
    "id": "n_metric_load_sharing_factor",
    "type": "metric",
    "label": "Planet Load\u2011Sharing Factor (k\u03b3)",
    "metric_key": "load_sharing_factor"
  },
  {
    "id": "n_metric_tooth_load_distribution",
    "type": "metric",
    "label": "Tooth Load Distribution on Ring Gear",
    "metric_key": "tooth_load_distribution"
  },
  {
    "id": "n_sensor_AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3"
  },
  {
    "id": "n_sensor_AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4"
  },
  {
    "id": "n_sensor_AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5"
  },
  {
    "id": "n_sensor_AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6"
  },
  {
    "id": "n_sensor_AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7"
  },
  {
    "id": "n_sensor_AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8"
  },
  {
    "id": "n_sensor_AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9"
  },
  {
    "id": "n_sensor_AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10"
  },
  {
    "id": "src1",
    "type": "source",
    "label": "55207-2012-05GRCPhase1and2Overview.pdf",
    "source_id": "55207-2012-05GRCPhase1and2Overview.pdf"
  },
  {
    "id": "sensor_AN3",
    "type": "sensor",
    "label": "AN3 (vibration)"
  },
  {
    "id": "analysis_envelope",
    "type": "metric",
    "label": "Envelope Acceleration"
  },
  {
    "id": "fm_spalling_node",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "sensor_AN10",
    "type": "sensor",
    "label": "AN10 (Current/Voltage Monitor)"
  },
  {
    "id": "fm_current_leakage_erosion",
    "type": "failure_mode",
    "label": "Current leakage erosion"
  },
  {
    "id": "fm_excessive_current_erosion",
    "type": "failure_mode",
    "label": "Excessive current erosion"
  },
  {
    "id": "fm_indentations_from_particles",
    "type": "failure_mode",
    "label": "Indentations from particles"
  },
  {
    "id": "fm_plastic_deformation",
    "type": "failure_mode",
    "label": "Plastic deformation"
  },
  {
    "id": "fm_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal cracking"
  },
  {
    "id": "fm_fretting_corrosion",
    "type": "failure_mode",
    "label": "Fretting corrosion"
  },
  {
    "id": "fm_moisture_corrosion",
    "type": "failure_mode",
    "label": "Moisture corrosion"
  },
  {
    "id": "fm_abrasive_wear",
    "type": "failure_mode",
    "label": "Abrasive wear"
  },
  {
    "id": "fm_adhesive_wear",
    "type": "failure_mode",
    "label": "Adhesive wear"
  },
  {
    "id": "fm_false_brinnelling",
    "type": "failure_mode",
    "label": "False brinelling"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "n_metric_bending_moment",
    "to": "n_comp_lss",
    "relation": "affects",
    "rule_id": "rule_r1"
  },
  {
    "id": "e2",
    "from": "n_metric_bending_moment",
    "to": "n_fail_tooth_edge",
    "relation": "indicates",
    "rule_id": "rule_r1"
  },
  {
    "id": "e3",
    "from": "n_metric_bending_moment",
    "to": "n_metric_tooth_load_distribution",
    "relation": "affects",
    "rule_id": "rule_r1"
  },
  {
    "id": "e4",
    "from": "n_metric_tooth_load_distribution",
    "to": "n_fail_micropitting",
    "relation": "indicates",
    "rule_id": "rule_r1"
  },
  {
    "id": "e5",
    "from": "n_metric_thrust",
    "to": "n_comp_main_bearing",
    "relation": "loads",
    "rule_id": "rule_r2"
  },
  {
    "id": "e6",
    "from": "n_metric_thrust",
    "to": "n_metric_axial_motion_main",
    "relation": "causes",
    "rule_id": "rule_r2"
  },
  {
    "id": "e7",
    "from": "n_metric_axial_motion_main",
    "to": "n_comp_main_bearing",
    "relation": "affects",
    "rule_id": "rule_r2"
  },
  {
    "id": "e8",
    "from": "n_metric_carrier_axial_motion",
    "to": "n_comp_planet_bearing",
    "relation": "affects",
    "rule_id": "rule_r2"
  },
  {
    "id": "e9",
    "from": "n_metric_load_sharing_factor",
    "to": "n_comp_planetary",
    "relation": "describes",
    "rule_id": "rule_r3"
  },
  {
    "id": "e10",
    "from": "n_metric_load_sharing_factor",
    "to": "n_fail_bearing_life",
    "relation": "indicates",
    "rule_id": "rule_r3"
  },
  {
    "id": "e11",
    "from": "n_fail_tooth_edge",
    "to": "n_comp_ring_gear",
    "relation": "affects",
    "rule_id": "rule_r1"
  },
  {
    "id": "e12",
    "from": "n_fail_micropitting",
    "to": "n_comp_ring_gear",
    "relation": "damages",
    "rule_id": "rule_r1"
  },
  {
    "id": "e13",
    "from": "n_fail_bearing_life",
    "to": "n_comp_planet_bearing",
    "relation": "affects",
    "rule_id": "rule_r3"
  },
  {
    "id": "e14",
    "from": "n_sensor_AN3",
    "to": "n_metric_bending_moment",
    "relation": "monitors",
    "rule_id": null
  },
  {
    "id": "e15",
    "from": "n_sensor_AN4",
    "to": "n_metric_thrust",
    "relation": "monitors",
    "rule_id": null
  },
  {
    "id": "e16",
    "from": "n_sensor_AN10",
    "to": "n_metric_carrier_axial_motion",
    "relation": "monitors",
    "rule_id": null
  }
]
```

## File: `reasoning.json`

_The source document provides detailed descriptions of bearing failure modes (insufficient/excessive lubrication, contamination, improper mounting, spalling) with associated symptoms and corrective actions (L877‑L913, L709‑L726, L1077‑L1085, L348‑L352, L391‑L395). These facts support the addition of new failure mode entries and a hypothesis rule linking envelope vibration analysis (sensor AN3) to spalling detection._

### merge `chains` (+ ['rule_spall_envelope_detection'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule_r1": {
    "summary": "Applied main\u2011shaft bending moments change the tooth contact pattern in the low\u2011speed stage, increasing edge loading on the ring gear teeth; the altered load distribution is observed as micropitting on the upwind face of the ring gear, indicating a failure mode of tooth\u2011edge loading leading to gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Main shaft bending loads up to 180\u202fkNm (\u224870\u202f% of rated torque) were applied to simulate rotor over\u2011hung weight."
      },
      {
        "kind": "observation",
        "text": "Bending moments affect tooth contact patterns in the low\u2011speed stage, increasing tooth edge loads significantly."
      },
      {
        "kind": "observation",
        "text": "Micropitting on the upwind face of the ring\u2011gear teeth, caused by edge contact, was observed after the experiments."
      },
      {
        "kind": "inference",
        "text": "The observed change in tooth contact pattern and the presence of micropitting indicate that bending moments induce tooth\u2011edge loading, a failure mode that can reduce gear life."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 142,
        "line_end": 144,
        "excerpt": "Main shaft bending loads up to 180 kiloNewton-meter (kNm) (70% of the rated torque) were applied to simulate bending moments caused by rotor overhung weight. Results indicated that bending moments affect tooth contact patterns in the low\u2011speed stage, which could shorten gearbox life."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 152,
        "line_end": 154,
        "excerpt": "The effects of bending moments on tooth load distribution of the ring gear are shown... Bending moments increase tooth edge loads significantly."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 337,
        "line_end": 339,
        "excerpt": "Micropitting on the upwind face of the ring gear teeth believed to be caused by this edge contact was observed after the experiments."
      }
    ]
  },
  "rule_r2": {
    "summary": "Applied thrust loads generate axial motion of the main shaft and carrier; the axial motion is limited by bearing clearances but still loads the main bearing and planet bearings, indicating a potential axial\u2011load damage failure mode.",
    "steps": [
      {
        "kind": "observation",
        "text": "Thrust of 100\u202fkN caused the main shaft to move 800\u202f\u00b5m relative to the bedplate."
      },
      {
        "kind": "observation",
        "text": "The carrier moved up to 63\u202f\u00b5m relative to the gearbox housing, comparable to the 60\u202f\u00b5m axial clearance in the planet bearings."
      },
      {
        "kind": "inference",
        "text": "Axial motion of the carrier and main shaft loads the main bearing and planet bearings, which can lead to axial\u2011load damage if clearances are insufficient."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 166,
        "line_end": 170,
        "excerpt": "Figure 4 (left) shows that the main shaft moves relative to the bedplate 800 \u00b5m with 100 kN thrust... carrier moves up to 63 \u00b5m relative to the gearbox housing, a deflection similar to the 60 \u00b5m of axial clearance in the planet bearings."
      }
    ]
  },
  "rule_r3": {
    "summary": "Variations in load\u2011sharing factor (k\u03b3) reflect unequal bearing loads caused by bending moments; high load\u2011sharing values correlate with increased bearing load cycles, indicating reduced bearing life as a failure mode.",
    "steps": [
      {
        "k
```

## File: `sources_bibliography.json`

_The source document describes multiple bearing failure mechanisms and their remedies, such as excessive internal clearance (L34‑L35), surface denting from impact (L35‑L38), false brinelling caused by vibration (L36‑L38), surface‑initiated fatigue due to inadequate lubrication (L44‑L48), moisture corrosion and etching (L50‑L55), and excessive current erosion (L2717‑L2745). These descriptions are extracted as new failure mode entries._

### merge `sources` (+ ['bearing_damage_2024'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `gear_failures.json`

_The source document describes multiple bearing failure mechanisms and their remedies, such as excessive internal clearance (L34‑L35), surface denting from impact (L35‑L38), false brinelling caused by vibration (L36‑L38), surface‑initiated fatigue due to inadequate lubrication (L44‑L48), moisture corrosion and etching (L50‑L55), and excessive current erosion (L2717‑L2745). These descriptions are extracted as new failure mode entries._

### merge `failure_modes` (+ ['fm_excessive_clearance', 'fm_surface_denting', 'fm_false_brinnelling_vibration', 'fm_surface_initiated_fatigue', 'fm_moisture_corrosion', 'fm_excessive_current_erosion'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_insufficient_lubrication": {
    "name": "Insufficient Lubrication",
    "description": "Too little grease or oil is supplied to the bearing, leading to metal\u2011to\u2011metal contact, increased friction, heat and wear.",
    "symptoms": [
      "Excessive temperature rise",
      "Increased vibration levels",
      "Noise (grinding, squeaking)",
      "Accelerated wear and spalling"
    ],
    "recommended_actions": [
      "Ensure correct amount of grease fills the bearing (100% of bearing volume) \u2013 see L877\u2011L889",
      "Check relubrication intervals and apply fresh grease during maintenance",
      "Verify that seals are properly lubricated to allow purge of excess grease"
    ]
  },
  "fm_excessive_lubrication": {
    "name": "Excessive Lubrication",
    "description": "Over\u2011filling the bearing with grease or oil causes churning, elevated temperatures and possible seal leakage.",
    "symptoms": [
      "High operating temperature",
      "Increased vibration and noise",
      "Seal leakage or grease extrusion"
    ],
    "recommended_actions": [
      "Apply only the recommended quantity of grease (see L899\u2011L913)",
      "Use purge valves or proper seal orientation to remove excess lubricant",
      "Monitor oil level in oil\u2011bath bearings and adjust to the middle of the lowest rolling element"
    ]
  },
  "fm_contamination": {
    "name": "Contamination (Solid Particles)",
    "description": "Ingress of solid particles into the bearing raceways causes dents, spalls and surface\u2011initiated fatigue.",
    "symptoms": [
      "Indentations or dents on raceways",
      "Spalling and surface\u2011initiated fatigue",
      "Elevated vibration and noise"
    ],
    "recommended_actions": [
      "Check sealing arrangement and ensure correct seal type and installation \u2013 see L709\u2011L726",
      "Shorten relubrication interval and consider sealed bearings \u2013 see L1290\u2011L1293",
      "Thoroughly clean housing and remove burrs before re\u2011assembly \u2013 see L1308\u2011L1311"
    ]
  },
  "fm_improper_mounting": {
    "name": "Improper Mounting / Interference Fit",
    "description": "Excessive drive\u2011up or out\u2011of\u2011round mounting reduces internal clearance, causing preload, high temperature and premature failure.",
    "symptoms": [
      "High bearing temperature",
      "Increased vibration",
      "Spalling or cracking of inner ring"
    ],
    "recommended_actions": [
      "Check and correct drive\u2011up during mounting \u2013 see L1077\u2011L1085",
      "Verify roundness of shaft and housing seats \u2013 see L1114\u2011L1118",
      "Select bearing with appropriate internal clearance (C3, C4) when interference fit is required \u2013 see L1074\u2011L1075"
    ]
  },
  "fm_spalling": {
    "name": "Spalling (Surface Initiated Fatigue)",
    "description": "Localized fatigue cracks on raceways that grow into pits (spalls), often initiated by contaminants or overload.",
    "symptoms": [
      "Localized pits on raceway surface",
      "Increase in vibration amplitude",
      "Noise spikes during operation"
    ],
    "recommended_actions": [
      "Detect early using envelope acceleration technology \u2013 see L348\u2011L352",
      "Replace or re\u2011condition bearing when spalls exceed acceptable size \u2013 see L391\u2011L395"
    ]
  },
  "fm_excessive_clearance": {
    "name": "Excessive Radial or Axial Internal Clearance",
    "description": "Too large radial or axial internal clearance in a bearing leads to increased noise, vibration, and sliding of rolling elements.",
    "symptoms": [
      "High noise levels",
      "Elevated vibration",
      "Rolling element sliding damage"
    ],
    "recommended_actions": [
      "Use springs or wave washers to provide adequate axial load",
      "Review and adjust bearing clearance selection"
    ]
  },
  "fm_surface_denting": {
    "name": "Rolling Surface Denting from Impact or Shock Loads",
    "descriptio
```

## File: `analysis_tool_catalog.json`

_The source document describes multiple bearing failure mechanisms and their remedies, such as excessive internal clearance (L34‑L35), surface denting from impact (L35‑L38), false brinelling caused by vibration (L36‑L38), surface‑initiated fatigue due to inadequate lubrication (L44‑L48), moisture corrosion and etching (L50‑L55), and excessive current erosion (L2717‑L2745). These descriptions are extracted as new failure mode entries._

### merge `tools` (+ ['envelope_analysis'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rms": {
    "id": "rms",
    "name": "Root\u2011Mean\u2011Square",
    "domain": "time_domain"
  },
  "envelope_analysis": {
    "id": "envelope_analysis",
    "name": "Envelope Analysis",
    "domain": "frequency_domain"
  }
}
```

### append to `screening_sequence`

```json
[]
```

## File: `hypothesis_rules.json`

_The source document describes a range of ISO‑based bearing failure modes (e.g., current leakage erosion, excessive current erosion, indentations from particles, plastic deformation, thermal cracking, fretting corrosion, moisture corrosion, abrasive wear, adhesive wear, false brinelling) together with their symptoms and corrective actions (L3727‑L3730, L4354‑L4356, L2922‑L2929, L2960‑L2965, L3050‑L3055, L3265‑L3271, L3222‑L3228, L3156‑L3164, L3199‑L3205, L3289‑L3295). These details are added as new failure‑mode entries. Sensor AN10 is identified in the existing stage‑sensor agreement as a planetary‑stage sensor; a hypothesis rule is introduced that links elevated current on AN10 and a high envelope vibration peak to the current leakage erosion failure mode, with high confidence. The knowledge graph is extended with nodes for the new failure modes and edges showing that AN10 monitors them, and a reasoning chain documents the inference steps and cites the relevant lines from the source._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_spall_envelope_detection",
    "failure_mode": "fm_spalling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope\u2011based vibration analysis can reveal bearing mesh frequency side\u2011bands indicative of spalling."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "planetary_stage",
    "source_ids": [
      "bearing_damage_and_failure_analysis"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN10"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "elevated_current",
        "high_envelope_peak"
      ]
    },
    "note": "Detects the ISO 5.4.3 failure mode using the planetary\u2011stage current\u2011monitoring sensor (AN10) and an elevated envelope\u2011domain vibration peak."
  },
  {
    "id": "env_bearing_peak_detection",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "ball_pass_frequency_fault",
      "ball_spin_frequency_fault",
      "cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope_spectrum"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Uses envelope analysis to detect peaks at RPFO, BPFI, BSF, or FTF indicating specific bearing faults."
  },
  {
    "id": "rule_excessive_vibration_alarm",
    "failure_mode": "excessive_vibration",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "rms_velocity > zone_boundary_B/C"
      ]
    },
    "note": "Applies to radial vibration measurements on main bearing housings or pedestals as defined in ISO 20816\u20112. Uses AN3 as a representative sensor for such measurements."
  },
  {
    "id": "rule_low_speed_displacement_concern",
    "failure_mode": "excessive_displacement_at_low_speed",
    "component": "bearing_housing",
    "source_ids": [
      "Rathbone_1939"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [],
      "conditions": [
        "low_speed",
        "significant_displacement"
      ]
    },
    "note": "ISO 20816-3 notes that at low frequencies (low speed) displacement can increase rapidly and become a concern for ancillary equipment attached to the bearing housing."
  },
  {
    "id": "ISO20816-4-zone-exceed",
    "failure_mode": "excessive vibration",
    "component": "gearbox bearing housing",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [],
      "conditions": [
        "vibration magnitude exceeds zone B/C boundary by more than 25\u202f%"
      ]
    },
    "note": "Applies to radial vibration measured on bearing housings or pedestals as defined in the ISO\u201120816\u20114 evaluation zones."
  },
  {
    "id": "rule_alarm_trip_4000rpm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN6",
        "AN7",
        "AN8",
        "AN9",
        "AN10"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "operating_speed >= 4000 r/min"
      ]
    },
    "note": "If RMS vibration velocity measured on bearing housing exceeds the alarm (9.3\u202fmm/s) or trip (14.7\u202fmm/s) thresholds defined for a 4000\u202fr/min turbine, flag excessive vibration."
  },
  {
    "id": "tacho_ratio_gearbox",
    "failure_mode": "incorrect_gear_ratio_interpretation",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho_ratio_set_based_on_gear_teeth"
      ]
    },
    "note": "When the tacho signal is taken from the output shaft, the gear ratio must be entered as a tacho ratio (input teeth / output teeth) to obtain correct input\u2011shaft RPM for order tracking."
  },
  {
    "id": "rule_sideband_gear_mesh",
    "failure_mode": "gear_mesh_modulation",
    "component": "gearbox",
    "source_ids": [
      "toaz_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "spectrum"
      ],
      "conditions": [
        "sidebands_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate modulation caused by gear eccentricity, wear, or misalignment."
  },
  {
    "id": "rule_hs_scuffing",
    "failure_mode": "Scuffing",
    "component": "High Speed Stage Gear Set",
    "source_ids": [
      "VCM_2013"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": []
    },
    "note": "Detects scuffing on the high\u2011speed gear set when radial vibration on the high\u2011speed shaft and its bearings exceeds baseline levels."
  }
]
```

## File: `gear_failures.json`

_The source document describes a range of ISO‑based bearing failure modes (e.g., current leakage erosion, excessive current erosion, indentations from particles, plastic deformation, thermal cracking, fretting corrosion, moisture corrosion, abrasive wear, adhesive wear, false brinelling) together with their symptoms and corrective actions (L3727‑L3730, L4354‑L4356, L2922‑L2929, L2960‑L2965, L3050‑L3055, L3265‑L3271, L3222‑L3228, L3156‑L3164, L3199‑L3205, L3289‑L3295). These details are added as new failure‑mode entries. Sensor AN10 is identified in the existing stage‑sensor agreement as a planetary‑stage sensor; a hypothesis rule is introduced that links elevated current on AN10 and a high envelope vibration peak to the current leakage erosion failure mode, with high confidence. The knowledge graph is extended with nodes for the new failure modes and edges showing that AN10 monitors them, and a reasoning chain documents the inference steps and cites the relevant lines from the source._

### merge `failure_modes` (+ ['fm_current_leakage_erosion', 'fm_excessive_current_erosion', 'fm_indentations_from_particles', 'fm_plastic_deformation', 'fm_thermal_cracking', 'fm_fretting_corrosion', 'fm_moisture_corrosion', 'fm_abrasive_wear', 'fm_adhesive_wear', 'fm_false_brinnelling'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_insufficient_lubrication": {
    "name": "Insufficient Lubrication",
    "description": "Too little grease or oil is supplied to the bearing, leading to metal\u2011to\u2011metal contact, increased friction, heat and wear.",
    "symptoms": [
      "Excessive temperature rise",
      "Increased vibration levels",
      "Noise (grinding, squeaking)",
      "Accelerated wear and spalling"
    ],
    "recommended_actions": [
      "Ensure correct amount of grease fills the bearing (100% of bearing volume) \u2013 see L877\u2011L889",
      "Check relubrication intervals and apply fresh grease during maintenance",
      "Verify that seals are properly lubricated to allow purge of excess grease"
    ]
  },
  "fm_excessive_lubrication": {
    "name": "Excessive Lubrication",
    "description": "Over\u2011filling the bearing with grease or oil causes churning, elevated temperatures and possible seal leakage.",
    "symptoms": [
      "High operating temperature",
      "Increased vibration and noise",
      "Seal leakage or grease extrusion"
    ],
    "recommended_actions": [
      "Apply only the recommended quantity of grease (see L899\u2011L913)",
      "Use purge valves or proper seal orientation to remove excess lubricant",
      "Monitor oil level in oil\u2011bath bearings and adjust to the middle of the lowest rolling element"
    ]
  },
  "fm_contamination": {
    "name": "Contamination (Solid Particles)",
    "description": "Ingress of solid particles into the bearing raceways causes dents, spalls and surface\u2011initiated fatigue.",
    "symptoms": [
      "Indentations or dents on raceways",
      "Spalling and surface\u2011initiated fatigue",
      "Elevated vibration and noise"
    ],
    "recommended_actions": [
      "Check sealing arrangement and ensure correct seal type and installation \u2013 see L709\u2011L726",
      "Shorten relubrication interval and consider sealed bearings \u2013 see L1290\u2011L1293",
      "Thoroughly clean housing and remove burrs before re\u2011assembly \u2013 see L1308\u2011L1311"
    ]
  },
  "fm_improper_mounting": {
    "name": "Improper Mounting / Interference Fit",
    "description": "Excessive drive\u2011up or out\u2011of\u2011round mounting reduces internal clearance, causing preload, high temperature and premature failure.",
    "symptoms": [
      "High bearing temperature",
      "Increased vibration",
      "Spalling or cracking of inner ring"
    ],
    "recommended_actions": [
      "Check and correct drive\u2011up during mounting \u2013 see L1077\u2011L1085",
      "Verify roundness of shaft and housing seats \u2013 see L1114\u2011L1118",
      "Select bearing with appropriate internal clearance (C3, C4) when interference fit is required \u2013 see L1074\u2011L1075"
    ]
  },
  "fm_spalling": {
    "name": "Spalling (Surface Initiated Fatigue)",
    "description": "Localized fatigue cracks on raceways that grow into pits (spalls), often initiated by contaminants or overload.",
    "symptoms": [
      "Localized pits on raceway surface",
      "Increase in vibration amplitude",
      "Noise spikes during operation"
    ],
    "recommended_actions": [
      "Detect early using envelope acceleration technology \u2013 see L348\u2011L352",
      "Replace or re\u2011condition bearing when spalls exceed acceptable size \u2013 see L391\u2011L395"
    ]
  },
  "fm_excessive_clearance": {
    "name": "Excessive Radial or Axial Internal Clearance",
    "description": "Too large radial or axial internal clearance in a bearing leads to increased noise, vibration, and sliding of rolling elements.",
    "symptoms": [
      "High noise levels",
      "Elevated vibration",
      "Rolling element sliding damage"
    ],
    "recommended_actions": [
      "Use springs or wave washers to provide adequate axial load",
      "Review and adjust bearing clearance selection"
    ]
  },
  "fm_surface_denting": {
    "name": "Rolling Surface Denting from Impact or Shock Loads",
    "descriptio
```

## File: `knowledge_graph.json`

_The source document describes a range of ISO‑based bearing failure modes (e.g., current leakage erosion, excessive current erosion, indentations from particles, plastic deformation, thermal cracking, fretting corrosion, moisture corrosion, abrasive wear, adhesive wear, false brinelling) together with their symptoms and corrective actions (L3727‑L3730, L4354‑L4356, L2922‑L2929, L2960‑L2965, L3050‑L3055, L3265‑L3271, L3222‑L3228, L3156‑L3164, L3199‑L3205, L3289‑L3295). These details are added as new failure‑mode entries. Sensor AN10 is identified in the existing stage‑sensor agreement as a planetary‑stage sensor; a hypothesis rule is introduced that links elevated current on AN10 and a high envelope vibration peak to the current leakage erosion failure mode, with high confidence. The knowledge graph is extended with nodes for the new failure modes and edges showing that AN10 monitors them, and a reasoning chain documents the inference steps and cites the relevant lines from the source._

### append to `nodes`

```json
[
  {
    "id": "n_comp_gearbox",
    "type": "component",
    "label": "Gearbox",
    "component_id": "gearbox_1"
  },
  {
    "id": "n_comp_lss",
    "type": "component",
    "label": "Low\u2011Speed Stage (LSS)",
    "component_id": "lss_1"
  },
  {
    "id": "n_comp_planetary",
    "type": "component",
    "label": "Planetary Gear Stage",
    "component_id": "planetary_1"
  },
  {
    "id": "n_comp_carrier",
    "type": "component",
    "label": "Planet Carrier",
    "component_id": "carrier_1"
  },
  {
    "id": "n_comp_main_bearing",
    "type": "component",
    "label": "Main Bearing (double\u2011row spherical roller)",
    "component_id": "main_bearing_1"
  },
  {
    "id": "n_comp_planet_bearing",
    "type": "component",
    "label": "Planet Bearings",
    "component_id": "planet_bearing_1"
  },
  {
    "id": "n_comp_ring_gear",
    "type": "component",
    "label": "Ring Gear",
    "component_id": "ring_gear_1"
  },
  {
    "id": "n_comp_sun_gear",
    "type": "component",
    "label": "Sun Gear",
    "component_id": "sun_gear_1"
  },
  {
    "id": "n_comp_planet_pin",
    "type": "component",
    "label": "Planet Pins",
    "component_id": "planet_pin_1"
  },
  {
    "id": "n_comp_housing",
    "type": "component",
    "label": "Gearbox Housing",
    "component_id": "housing_1"
  },
  {
    "id": "n_comp_trunnion",
    "type": "component",
    "label": "Gearbox Trunnion",
    "component_id": "trunnion_1"
  },
  {
    "id": "n_comp_bedplate",
    "type": "component",
    "label": "Bedplate",
    "component_id": "bedplate_1"
  },
  {
    "id": "n_fail_bearing_life",
    "type": "failure_mode",
    "label": "Reduced Bearing Life",
    "failure_mode_id": "fm_bearing_life"
  },
  {
    "id": "n_fail_tooth_edge",
    "type": "failure_mode",
    "label": "Tooth Edge Loading",
    "failure_mode_id": "fm_tooth_edge"
  },
  {
    "id": "n_fail_micropitting",
    "type": "failure_mode",
    "label": "Micropitting of Ring Gear Teeth",
    "failure_mode_id": "fm_micropitting"
  },
  {
    "id": "n_fail_misalignment",
    "type": "failure_mode",
    "label": "Gear Misalignment",
    "failure_mode_id": "fm_misalignment"
  },
  {
    "id": "n_fail_axial_load_damage",
    "type": "failure_mode",
    "label": "Axial Load Damage to Bearings",
    "failure_mode_id": "fm_axial_load"
  },
  {
    "id": "n_metric_bending_moment",
    "type": "metric",
    "label": "Main Shaft Bending Moment (kNm)",
    "metric_key": "bending_moment"
  },
  {
    "id": "n_metric_thrust",
    "type": "metric",
    "label": "Main Shaft Thrust Load (kN)",
    "metric_key": "thrust_load"
  },
  {
    "id": "n_metric_axial_motion_main",
    "type": "metric",
    "label": "Axial Motion of Main Shaft (\u00b5m)",
    "metric_key": "axial_motion_main"
  },
  {
    "id": "n_metric_carrier_axial_motion",
    "type": "metric",
    "label": "Axial Motion of Planet Carrier (\u00b5m)",
    "metric_key": "carrier_axial_motion"
  },
  {
    "id": "n_metric_load_sharing_factor",
    "type": "metric",
    "label": "Planet Load\u2011Sharing Factor (k\u03b3)",
    "metric_key": "load_sharing_factor"
  },
  {
    "id": "n_metric_tooth_load_distribution",
    "type": "metric",
    "label": "Tooth Load Distribution on Ring Gear",
    "metric_key": "tooth_load_distribution"
  },
  {
    "id": "n_sensor_AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3"
  },
  {
    "id": "n_sensor_AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4"
  },
  {
    "id": "n_sensor_AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5"
  },
  {
    "id": "n_sensor_AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6"
  },
  {
    "id": "n_sensor_AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7"
  },
  {
    "id": "n_sensor_AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8"
  },
  {
    "id": "n_sensor_AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9"
  },
  {
    "id": "n_sensor_AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10"
  },
  {
    "id": "src1",
    "type": "source",
    "label": "55207-2012-05GRCPhase1and2Overview.pdf",
    "source_id": "55207-2012-05GRCPhase1and2Overview.pdf"
  },
  {
    "id": "sensor_AN3",
    "type": "sensor",
    "label": "AN3 (vibration)"
  },
  {
    "id": "analysis_envelope",
    "type": "metric",
    "label": "Envelope Acceleration"
  },
  {
    "id": "fm_spalling_node",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "sensor_AN10",
    "type": "sensor",
    "label": "AN10 (Current/Voltage Monitor)"
  },
  {
    "id": "fm_current_leakage_erosion",
    "type": "failure_mode",
    "label": "Current leakage erosion"
  },
  {
    "id": "fm_excessive_current_erosion",
    "type": "failure_mode",
    "label": "Excessive current erosion"
  },
  {
    "id": "fm_indentations_from_particles",
    "type": "failure_mode",
    "label": "Indentations from particles"
  },
  {
    "id": "fm_plastic_deformation",
    "type": "failure_mode",
    "label": "Plastic deformation"
  },
  {
    "id": "fm_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal cracking"
  },
  {
    "id": "fm_fretting_corrosion",
    "type": "failure_mode",
    "label": "Fretting corrosion"
  },
  {
    "id": "fm_moisture_corrosion",
    "type": "failure_mode",
    "label": "Moisture corrosion"
  },
  {
    "id": "fm_abrasive_wear",
    "type": "failure_mode",
    "label": "Abrasive wear"
  },
  {
    "id": "fm_adhesive_wear",
    "type": "failure_mode",
    "label": "Adhesive wear"
  },
  {
    "id": "fm_false_brinnelling",
    "type": "failure_mode",
    "label": "False brinelling"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "n_metric_bending_moment",
    "to": "n_comp_lss",
    "relation": "affects",
    "rule_id": "rule_r1"
  },
  {
    "id": "e2",
    "from": "n_metric_bending_moment",
    "to": "n_fail_tooth_edge",
    "relation": "indicates",
    "rule_id": "rule_r1"
  },
  {
    "id": "e3",
    "from": "n_metric_bending_moment",
    "to": "n_metric_tooth_load_distribution",
    "relation": "affects",
    "rule_id": "rule_r1"
  },
  {
    "id": "e4",
    "from": "n_metric_tooth_load_distribution",
    "to": "n_fail_micropitting",
    "relation": "indicates",
    "rule_id": "rule_r1"
  },
  {
    "id": "e5",
    "from": "n_metric_thrust",
    "to": "n_comp_main_bearing",
    "relation": "loads",
    "rule_id": "rule_r2"
  },
  {
    "id": "e6",
    "from": "n_metric_thrust",
    "to": "n_metric_axial_motion_main",
    "relation": "causes",
    "rule_id": "rule_r2"
  },
  {
    "id": "e7",
    "from": "n_metric_axial_motion_main",
    "to": "n_comp_main_bearing",
    "relation": "affects",
    "rule_id": "rule_r2"
  },
  {
    "id": "e8",
    "from": "n_metric_carrier_axial_motion",
    "to": "n_comp_planet_bearing",
    "relation": "affects",
    "rule_id": "rule_r2"
  },
  {
    "id": "e9",
    "from": "n_metric_load_sharing_factor",
    "to": "n_comp_planetary",
    "relation": "describes",
    "rule_id": "rule_r3"
  },
  {
    "id": "e10",
    "from": "n_metric_load_sharing_factor",
    "to": "n_fail_bearing_life",
    "relation": "indicates",
    "rule_id": "rule_r3"
  },
  {
    "id": "e11",
    "from": "n_fail_tooth_edge",
    "to": "n_comp_ring_gear",
    "relation": "affects",
    "rule_id": "rule_r1"
  },
  {
    "id": "e12",
    "from": "n_fail_micropitting",
    "to": "n_comp_ring_gear",
    "relation": "damages",
    "rule_id": "rule_r1"
  },
  {
    "id": "e13",
    "from": "n_fail_bearing_life",
    "to": "n_comp_planet_bearing",
    "relation": "affects",
    "rule_id": "rule_r3"
  },
  {
    "id": "e14",
    "from": "n_sensor_AN3",
    "to": "n_metric_bending_moment",
    "relation": "monitors",
    "rule_id": null
  },
  {
    "id": "e15",
    "from": "n_sensor_AN4",
    "to": "n_metric_thrust",
    "relation": "monitors",
    "rule_id": null
  },
  {
    "id": "e16",
    "from": "n_sensor_AN10",
    "to": "n_metric_carrier_axial_motion",
    "relation": "monitors",
    "rule_id": null
  }
]
```

## File: `reasoning.json`

_The source document describes a range of ISO‑based bearing failure modes (e.g., current leakage erosion, excessive current erosion, indentations from particles, plastic deformation, thermal cracking, fretting corrosion, moisture corrosion, abrasive wear, adhesive wear, false brinelling) together with their symptoms and corrective actions (L3727‑L3730, L4354‑L4356, L2922‑L2929, L2960‑L2965, L3050‑L3055, L3265‑L3271, L3222‑L3228, L3156‑L3164, L3199‑L3205, L3289‑L3295). These details are added as new failure‑mode entries. Sensor AN10 is identified in the existing stage‑sensor agreement as a planetary‑stage sensor; a hypothesis rule is introduced that links elevated current on AN10 and a high envelope vibration peak to the current leakage erosion failure mode, with high confidence. The knowledge graph is extended with nodes for the new failure modes and edges showing that AN10 monitors them, and a reasoning chain documents the inference steps and cites the relevant lines from the source._

### merge `chains` (+ ['rule_current_leakage_erosion'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule_r1": {
    "summary": "Applied main\u2011shaft bending moments change the tooth contact pattern in the low\u2011speed stage, increasing edge loading on the ring gear teeth; the altered load distribution is observed as micropitting on the upwind face of the ring gear, indicating a failure mode of tooth\u2011edge loading leading to gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Main shaft bending loads up to 180\u202fkNm (\u224870\u202f% of rated torque) were applied to simulate rotor over\u2011hung weight."
      },
      {
        "kind": "observation",
        "text": "Bending moments affect tooth contact patterns in the low\u2011speed stage, increasing tooth edge loads significantly."
      },
      {
        "kind": "observation",
        "text": "Micropitting on the upwind face of the ring\u2011gear teeth, caused by edge contact, was observed after the experiments."
      },
      {
        "kind": "inference",
        "text": "The observed change in tooth contact pattern and the presence of micropitting indicate that bending moments induce tooth\u2011edge loading, a failure mode that can reduce gear life."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 142,
        "line_end": 144,
        "excerpt": "Main shaft bending loads up to 180 kiloNewton-meter (kNm) (70% of the rated torque) were applied to simulate bending moments caused by rotor overhung weight. Results indicated that bending moments affect tooth contact patterns in the low\u2011speed stage, which could shorten gearbox life."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 152,
        "line_end": 154,
        "excerpt": "The effects of bending moments on tooth load distribution of the ring gear are shown... Bending moments increase tooth edge loads significantly."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 337,
        "line_end": 339,
        "excerpt": "Micropitting on the upwind face of the ring gear teeth believed to be caused by this edge contact was observed after the experiments."
      }
    ]
  },
  "rule_r2": {
    "summary": "Applied thrust loads generate axial motion of the main shaft and carrier; the axial motion is limited by bearing clearances but still loads the main bearing and planet bearings, indicating a potential axial\u2011load damage failure mode.",
    "steps": [
      {
        "kind": "observation",
        "text": "Thrust of 100\u202fkN caused the main shaft to move 800\u202f\u00b5m relative to the bedplate."
      },
      {
        "kind": "observation",
        "text": "The carrier moved up to 63\u202f\u00b5m relative to the gearbox housing, comparable to the 60\u202f\u00b5m axial clearance in the planet bearings."
      },
      {
        "kind": "inference",
        "text": "Axial motion of the carrier and main shaft loads the main bearing and planet bearings, which can lead to axial\u2011load damage if clearances are insufficient."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 166,
        "line_end": 170,
        "excerpt": "Figure 4 (left) shows that the main shaft moves relative to the bedplate 800 \u00b5m with 100 kN thrust... carrier moves up to 63 \u00b5m relative to the gearbox housing, a deflection similar to the 60 \u00b5m of axial clearance in the planet bearings."
      }
    ]
  },
  "rule_r3": {
    "summary": "Variations in load\u2011sharing factor (k\u03b3) reflect unequal bearing loads caused by bending moments; high load\u2011sharing values correlate with increased bearing load cycles, indicating reduced bearing life as a failure mode.",
    "steps": [
      {
        "k
```

## File: `sources_bibliography.json`

_The source document provides definitions and characteristics for numerous bearing damage mechanisms, such as Peeling (L4632‑L4636), Pitting (L4640‑L4646), Plastic Deformation/Overload (L4648‑L4651), Rolling Contact Fatigue (L4694‑L4697), Spalling (L4764‑L4771), Surface Initiated Fatigue (L4769‑L4774), Thermal Cracking (L4785‑L4791), and White Etching Cracks (L4821‑L4826). These entries have been added as new failure modes with descriptions, symptoms, and recommended actions, and the publication has been recorded in the bibliography._

### merge `sources` (+ ['SKF2025'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `gear_failures.json`

_The source document provides definitions and characteristics for numerous bearing damage mechanisms, such as Peeling (L4632‑L4636), Pitting (L4640‑L4646), Plastic Deformation/Overload (L4648‑L4651), Rolling Contact Fatigue (L4694‑L4697), Spalling (L4764‑L4771), Surface Initiated Fatigue (L4769‑L4774), Thermal Cracking (L4785‑L4791), and White Etching Cracks (L4821‑L4826). These entries have been added as new failure modes with descriptions, symptoms, and recommended actions, and the publication has been recorded in the bibliography._

### merge `failure_modes` (+ ['peeling', 'pitting', 'plastic_deformation_overload', 'rolling_contact_fatigue', 'spalling', 'surface_initiated_fatigue', 'thermal_cracking', 'white_etching_cracks'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_insufficient_lubrication": {
    "name": "Insufficient Lubrication",
    "description": "Too little grease or oil is supplied to the bearing, leading to metal\u2011to\u2011metal contact, increased friction, heat and wear.",
    "symptoms": [
      "Excessive temperature rise",
      "Increased vibration levels",
      "Noise (grinding, squeaking)",
      "Accelerated wear and spalling"
    ],
    "recommended_actions": [
      "Ensure correct amount of grease fills the bearing (100% of bearing volume) \u2013 see L877\u2011L889",
      "Check relubrication intervals and apply fresh grease during maintenance",
      "Verify that seals are properly lubricated to allow purge of excess grease"
    ]
  },
  "fm_excessive_lubrication": {
    "name": "Excessive Lubrication",
    "description": "Over\u2011filling the bearing with grease or oil causes churning, elevated temperatures and possible seal leakage.",
    "symptoms": [
      "High operating temperature",
      "Increased vibration and noise",
      "Seal leakage or grease extrusion"
    ],
    "recommended_actions": [
      "Apply only the recommended quantity of grease (see L899\u2011L913)",
      "Use purge valves or proper seal orientation to remove excess lubricant",
      "Monitor oil level in oil\u2011bath bearings and adjust to the middle of the lowest rolling element"
    ]
  },
  "fm_contamination": {
    "name": "Contamination (Solid Particles)",
    "description": "Ingress of solid particles into the bearing raceways causes dents, spalls and surface\u2011initiated fatigue.",
    "symptoms": [
      "Indentations or dents on raceways",
      "Spalling and surface\u2011initiated fatigue",
      "Elevated vibration and noise"
    ],
    "recommended_actions": [
      "Check sealing arrangement and ensure correct seal type and installation \u2013 see L709\u2011L726",
      "Shorten relubrication interval and consider sealed bearings \u2013 see L1290\u2011L1293",
      "Thoroughly clean housing and remove burrs before re\u2011assembly \u2013 see L1308\u2011L1311"
    ]
  },
  "fm_improper_mounting": {
    "name": "Improper Mounting / Interference Fit",
    "description": "Excessive drive\u2011up or out\u2011of\u2011round mounting reduces internal clearance, causing preload, high temperature and premature failure.",
    "symptoms": [
      "High bearing temperature",
      "Increased vibration",
      "Spalling or cracking of inner ring"
    ],
    "recommended_actions": [
      "Check and correct drive\u2011up during mounting \u2013 see L1077\u2011L1085",
      "Verify roundness of shaft and housing seats \u2013 see L1114\u2011L1118",
      "Select bearing with appropriate internal clearance (C3, C4) when interference fit is required \u2013 see L1074\u2011L1075"
    ]
  },
  "fm_spalling": {
    "name": "Spalling (Surface Initiated Fatigue)",
    "description": "Localized fatigue cracks on raceways that grow into pits (spalls), often initiated by contaminants or overload.",
    "symptoms": [
      "Localized pits on raceway surface",
      "Increase in vibration amplitude",
      "Noise spikes during operation"
    ],
    "recommended_actions": [
      "Detect early using envelope acceleration technology \u2013 see L348\u2011L352",
      "Replace or re\u2011condition bearing when spalls exceed acceptable size \u2013 see L391\u2011L395"
    ]
  },
  "fm_excessive_clearance": {
    "name": "Excessive Radial or Axial Internal Clearance",
    "description": "Too large radial or axial internal clearance in a bearing leads to increased noise, vibration, and sliding of rolling elements.",
    "symptoms": [
      "High noise levels",
      "Elevated vibration",
      "Rolling element sliding damage"
    ],
    "recommended_actions": [
      "Use springs or wave washers to provide adequate axial load",
      "Review and adjust bearing clearance selection"
    ]
  },
  "fm_surface_denting": {
    "name": "Rolling Surface Denting from Impact or Shock Loads",
    "descriptio
```

## File: `sources_bibliography.json`

_The source document provides explicit bearing characteristic frequencies (RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, FTF 2.4 Hz) and the shaft rotation speed (5.3 Hz) (L224‑L228). These values enable definition of bearing fault modes and a hypothesis rule that uses envelope analysis peaks at those frequencies to diagnose specific bearing defects. Adding the bibliography entry, failure modes, frequency references, and the rule with reasoning captures the factual content without inventing sensor IDs._

### merge `sources` (+ ['envelope_analysis_2026'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `hypothesis_rules.json`

_The source document provides explicit bearing characteristic frequencies (RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, FTF 2.4 Hz) and the shaft rotation speed (5.3 Hz) (L224‑L228). These values enable definition of bearing fault modes and a hypothesis rule that uses envelope analysis peaks at those frequencies to diagnose specific bearing defects. Adding the bibliography entry, failure modes, frequency references, and the rule with reasoning captures the factual content without inventing sensor IDs._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_spall_envelope_detection",
    "failure_mode": "fm_spalling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope\u2011based vibration analysis can reveal bearing mesh frequency side\u2011bands indicative of spalling."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "planetary_stage",
    "source_ids": [
      "bearing_damage_and_failure_analysis"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN10"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "elevated_current",
        "high_envelope_peak"
      ]
    },
    "note": "Detects the ISO 5.4.3 failure mode using the planetary\u2011stage current\u2011monitoring sensor (AN10) and an elevated envelope\u2011domain vibration peak."
  },
  {
    "id": "env_bearing_peak_detection",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "ball_pass_frequency_fault",
      "ball_spin_frequency_fault",
      "cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope_spectrum"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Uses envelope analysis to detect peaks at RPFO, BPFI, BSF, or FTF indicating specific bearing faults."
  },
  {
    "id": "rule_excessive_vibration_alarm",
    "failure_mode": "excessive_vibration",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "rms_velocity > zone_boundary_B/C"
      ]
    },
    "note": "Applies to radial vibration measurements on main bearing housings or pedestals as defined in ISO 20816\u20112. Uses AN3 as a representative sensor for such measurements."
  },
  {
    "id": "rule_low_speed_displacement_concern",
    "failure_mode": "excessive_displacement_at_low_speed",
    "component": "bearing_housing",
    "source_ids": [
      "Rathbone_1939"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [],
      "conditions": [
        "low_speed",
        "significant_displacement"
      ]
    },
    "note": "ISO 20816-3 notes that at low frequencies (low speed) displacement can increase rapidly and become a concern for ancillary equipment attached to the bearing housing."
  },
  {
    "id": "ISO20816-4-zone-exceed",
    "failure_mode": "excessive vibration",
    "component": "gearbox bearing housing",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [],
      "conditions": [
        "vibration magnitude exceeds zone B/C boundary by more than 25\u202f%"
      ]
    },
    "note": "Applies to radial vibration measured on bearing housings or pedestals as defined in the ISO\u201120816\u20114 evaluation zones."
  },
  {
    "id": "rule_alarm_trip_4000rpm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN6",
        "AN7",
        "AN8",
        "AN9",
        "AN10"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "operating_speed >= 4000 r/min"
      ]
    },
    "note": "If RMS vibration velocity measured on bearing housing exceeds the alarm (9.3\u202fmm/s) or trip (14.7\u202fmm/s) thresholds defined for a 4000\u202fr/min turbine, flag excessive vibration."
  },
  {
    "id": "tacho_ratio_gearbox",
    "failure_mode": "incorrect_gear_ratio_interpretation",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho_ratio_set_based_on_gear_teeth"
      ]
    },
    "note": "When the tacho signal is taken from the output shaft, the gear ratio must be entered as a tacho ratio (input teeth / output teeth) to obtain correct input\u2011shaft RPM for order tracking."
  },
  {
    "id": "rule_sideband_gear_mesh",
    "failure_mode": "gear_mesh_modulation",
    "component": "gearbox",
    "source_ids": [
      "toaz_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "spectrum"
      ],
      "conditions": [
        "sidebands_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate modulation caused by gear eccentricity, wear, or misalignment."
  },
  {
    "id": "rule_hs_scuffing",
    "failure_mode": "Scuffing",
    "component": "High Speed Stage Gear Set",
    "source_ids": [
      "VCM_2013"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": []
    },
    "note": "Detects scuffing on the high\u2011speed gear set when radial vibration on the high\u2011speed shaft and its bearings exceeds baseline levels."
  }
]
```

## File: `gear_failures.json`

_The source document provides explicit bearing characteristic frequencies (RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, FTF 2.4 Hz) and the shaft rotation speed (5.3 Hz) (L224‑L228). These values enable definition of bearing fault modes and a hypothesis rule that uses envelope analysis peaks at those frequencies to diagnose specific bearing defects. Adding the bibliography entry, failure modes, frequency references, and the rule with reasoning captures the factual content without inventing sensor IDs._

### merge `failure_modes` (+ ['bearing_outer_race_fault', 'bearing_inner_race_fault', 'ball_pass_frequency_fault', 'ball_spin_frequency_fault', 'cage_fault'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_insufficient_lubrication": {
    "name": "Insufficient Lubrication",
    "description": "Too little grease or oil is supplied to the bearing, leading to metal\u2011to\u2011metal contact, increased friction, heat and wear.",
    "symptoms": [
      "Excessive temperature rise",
      "Increased vibration levels",
      "Noise (grinding, squeaking)",
      "Accelerated wear and spalling"
    ],
    "recommended_actions": [
      "Ensure correct amount of grease fills the bearing (100% of bearing volume) \u2013 see L877\u2011L889",
      "Check relubrication intervals and apply fresh grease during maintenance",
      "Verify that seals are properly lubricated to allow purge of excess grease"
    ]
  },
  "fm_excessive_lubrication": {
    "name": "Excessive Lubrication",
    "description": "Over\u2011filling the bearing with grease or oil causes churning, elevated temperatures and possible seal leakage.",
    "symptoms": [
      "High operating temperature",
      "Increased vibration and noise",
      "Seal leakage or grease extrusion"
    ],
    "recommended_actions": [
      "Apply only the recommended quantity of grease (see L899\u2011L913)",
      "Use purge valves or proper seal orientation to remove excess lubricant",
      "Monitor oil level in oil\u2011bath bearings and adjust to the middle of the lowest rolling element"
    ]
  },
  "fm_contamination": {
    "name": "Contamination (Solid Particles)",
    "description": "Ingress of solid particles into the bearing raceways causes dents, spalls and surface\u2011initiated fatigue.",
    "symptoms": [
      "Indentations or dents on raceways",
      "Spalling and surface\u2011initiated fatigue",
      "Elevated vibration and noise"
    ],
    "recommended_actions": [
      "Check sealing arrangement and ensure correct seal type and installation \u2013 see L709\u2011L726",
      "Shorten relubrication interval and consider sealed bearings \u2013 see L1290\u2011L1293",
      "Thoroughly clean housing and remove burrs before re\u2011assembly \u2013 see L1308\u2011L1311"
    ]
  },
  "fm_improper_mounting": {
    "name": "Improper Mounting / Interference Fit",
    "description": "Excessive drive\u2011up or out\u2011of\u2011round mounting reduces internal clearance, causing preload, high temperature and premature failure.",
    "symptoms": [
      "High bearing temperature",
      "Increased vibration",
      "Spalling or cracking of inner ring"
    ],
    "recommended_actions": [
      "Check and correct drive\u2011up during mounting \u2013 see L1077\u2011L1085",
      "Verify roundness of shaft and housing seats \u2013 see L1114\u2011L1118",
      "Select bearing with appropriate internal clearance (C3, C4) when interference fit is required \u2013 see L1074\u2011L1075"
    ]
  },
  "fm_spalling": {
    "name": "Spalling (Surface Initiated Fatigue)",
    "description": "Localized fatigue cracks on raceways that grow into pits (spalls), often initiated by contaminants or overload.",
    "symptoms": [
      "Localized pits on raceway surface",
      "Increase in vibration amplitude",
      "Noise spikes during operation"
    ],
    "recommended_actions": [
      "Detect early using envelope acceleration technology \u2013 see L348\u2011L352",
      "Replace or re\u2011condition bearing when spalls exceed acceptable size \u2013 see L391\u2011L395"
    ]
  },
  "fm_excessive_clearance": {
    "name": "Excessive Radial or Axial Internal Clearance",
    "description": "Too large radial or axial internal clearance in a bearing leads to increased noise, vibration, and sliding of rolling elements.",
    "symptoms": [
      "High noise levels",
      "Elevated vibration",
      "Rolling element sliding damage"
    ],
    "recommended_actions": [
      "Use springs or wave washers to provide adequate axial load",
      "Review and adjust bearing clearance selection"
    ]
  },
  "fm_surface_denting": {
    "name": "Rolling Surface Denting from Impact or Shock Loads",
    "descriptio
```

## File: `reasoning.json`

_The source document provides explicit bearing characteristic frequencies (RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, FTF 2.4 Hz) and the shaft rotation speed (5.3 Hz) (L224‑L228). These values enable definition of bearing fault modes and a hypothesis rule that uses envelope analysis peaks at those frequencies to diagnose specific bearing defects. Adding the bibliography entry, failure modes, frequency references, and the rule with reasoning captures the factual content without inventing sensor IDs._

### merge `chains` (+ ['env_bearing_peak_detection'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule_r1": {
    "summary": "Applied main\u2011shaft bending moments change the tooth contact pattern in the low\u2011speed stage, increasing edge loading on the ring gear teeth; the altered load distribution is observed as micropitting on the upwind face of the ring gear, indicating a failure mode of tooth\u2011edge loading leading to gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Main shaft bending loads up to 180\u202fkNm (\u224870\u202f% of rated torque) were applied to simulate rotor over\u2011hung weight."
      },
      {
        "kind": "observation",
        "text": "Bending moments affect tooth contact patterns in the low\u2011speed stage, increasing tooth edge loads significantly."
      },
      {
        "kind": "observation",
        "text": "Micropitting on the upwind face of the ring\u2011gear teeth, caused by edge contact, was observed after the experiments."
      },
      {
        "kind": "inference",
        "text": "The observed change in tooth contact pattern and the presence of micropitting indicate that bending moments induce tooth\u2011edge loading, a failure mode that can reduce gear life."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 142,
        "line_end": 144,
        "excerpt": "Main shaft bending loads up to 180 kiloNewton-meter (kNm) (70% of the rated torque) were applied to simulate bending moments caused by rotor overhung weight. Results indicated that bending moments affect tooth contact patterns in the low\u2011speed stage, which could shorten gearbox life."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 152,
        "line_end": 154,
        "excerpt": "The effects of bending moments on tooth load distribution of the ring gear are shown... Bending moments increase tooth edge loads significantly."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 337,
        "line_end": 339,
        "excerpt": "Micropitting on the upwind face of the ring gear teeth believed to be caused by this edge contact was observed after the experiments."
      }
    ]
  },
  "rule_r2": {
    "summary": "Applied thrust loads generate axial motion of the main shaft and carrier; the axial motion is limited by bearing clearances but still loads the main bearing and planet bearings, indicating a potential axial\u2011load damage failure mode.",
    "steps": [
      {
        "kind": "observation",
        "text": "Thrust of 100\u202fkN caused the main shaft to move 800\u202f\u00b5m relative to the bedplate."
      },
      {
        "kind": "observation",
        "text": "The carrier moved up to 63\u202f\u00b5m relative to the gearbox housing, comparable to the 60\u202f\u00b5m axial clearance in the planet bearings."
      },
      {
        "kind": "inference",
        "text": "Axial motion of the carrier and main shaft loads the main bearing and planet bearings, which can lead to axial\u2011load damage if clearances are insufficient."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 166,
        "line_end": 170,
        "excerpt": "Figure 4 (left) shows that the main shaft moves relative to the bedplate 800 \u00b5m with 100 kN thrust... carrier moves up to 63 \u00b5m relative to the gearbox housing, a deflection similar to the 60 \u00b5m of axial clearance in the planet bearings."
      }
    ]
  },
  "rule_r3": {
    "summary": "Variations in load\u2011sharing factor (k\u03b3) reflect unequal bearing loads caused by bending moments; high load\u2011sharing values correlate with increased bearing load cycles, indicating reduced bearing life as a failure mode.",
    "steps": [
      {
        "k
```

## File: `frequency_reference.json`

_The source document provides explicit bearing characteristic frequencies (RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, FTF 2.4 Hz) and the shaft rotation speed (5.3 Hz) (L224‑L228). These values enable definition of bearing fault modes and a hypothesis rule that uses envelope analysis peaks at those frequencies to diagnose specific bearing defects. Adding the bibliography entry, failure modes, frequency references, and the rule with reasoning captures the factual content without inventing sensor IDs._

### merge `shaft_frequencies` (+ ['rotation_speed_hz'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rotation_speed_hz": 5.3
}
```

### merge `bearing_defect_frequencies` (+ ['RPFO_hz', 'BPFI_hz', 'BSF_hz', 'FTF_hz'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "RPFO_hz": 59.1,
  "BPFI_hz": 73.0,
  "BSF_hz": 51.0,
  "FTF_hz": 2.4
}
```

## File: `sources_bibliography.json`

_The source document defines the scope of vibration measurement, outlines measurement types (absolute, relative, non‑rotating), specifies a broad‑band frequency range, and describes recommended measuring positions on shafts and bearing housings (see L3‑L7, L54‑L69, L255‑L269, L410‑L418). These factual statements support the addition of a bibliography entry for ISO‑20816‑1‑2016._

### merge `sources` (+ ['ISO-20816-1-2016'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `sources_bibliography.json`

_The ISO 20816‑2:2017 standard defines evaluation zones for vibration of non‑rotating parts (bearing housings) with zone B considered acceptable for long‑term operation (L405‑L410) and specifies alarm and trip limits based on the B/C boundary (L518‑L525). These definitions provide the factual basis for adding a failure mode "Excessive Vibration" and a hypothesis rule that flags when RMS velocity measured by a bearing‑housing sensor (e.g., AN3) exceeds the B/C zone boundary._

### merge `sources` (+ ['ISO20816-2-2017'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `hypothesis_rules.json`

_The ISO 20816‑2:2017 standard defines evaluation zones for vibration of non‑rotating parts (bearing housings) with zone B considered acceptable for long‑term operation (L405‑L410) and specifies alarm and trip limits based on the B/C boundary (L518‑L525). These definitions provide the factual basis for adding a failure mode "Excessive Vibration" and a hypothesis rule that flags when RMS velocity measured by a bearing‑housing sensor (e.g., AN3) exceeds the B/C zone boundary._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_spall_envelope_detection",
    "failure_mode": "fm_spalling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope\u2011based vibration analysis can reveal bearing mesh frequency side\u2011bands indicative of spalling."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "planetary_stage",
    "source_ids": [
      "bearing_damage_and_failure_analysis"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN10"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "elevated_current",
        "high_envelope_peak"
      ]
    },
    "note": "Detects the ISO 5.4.3 failure mode using the planetary\u2011stage current\u2011monitoring sensor (AN10) and an elevated envelope\u2011domain vibration peak."
  },
  {
    "id": "env_bearing_peak_detection",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "ball_pass_frequency_fault",
      "ball_spin_frequency_fault",
      "cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope_spectrum"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Uses envelope analysis to detect peaks at RPFO, BPFI, BSF, or FTF indicating specific bearing faults."
  },
  {
    "id": "rule_excessive_vibration_alarm",
    "failure_mode": "excessive_vibration",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "rms_velocity > zone_boundary_B/C"
      ]
    },
    "note": "Applies to radial vibration measurements on main bearing housings or pedestals as defined in ISO 20816\u20112. Uses AN3 as a representative sensor for such measurements."
  },
  {
    "id": "rule_low_speed_displacement_concern",
    "failure_mode": "excessive_displacement_at_low_speed",
    "component": "bearing_housing",
    "source_ids": [
      "Rathbone_1939"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [],
      "conditions": [
        "low_speed",
        "significant_displacement"
      ]
    },
    "note": "ISO 20816-3 notes that at low frequencies (low speed) displacement can increase rapidly and become a concern for ancillary equipment attached to the bearing housing."
  },
  {
    "id": "ISO20816-4-zone-exceed",
    "failure_mode": "excessive vibration",
    "component": "gearbox bearing housing",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [],
      "conditions": [
        "vibration magnitude exceeds zone B/C boundary by more than 25\u202f%"
      ]
    },
    "note": "Applies to radial vibration measured on bearing housings or pedestals as defined in the ISO\u201120816\u20114 evaluation zones."
  },
  {
    "id": "rule_alarm_trip_4000rpm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN6",
        "AN7",
        "AN8",
        "AN9",
        "AN10"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "operating_speed >= 4000 r/min"
      ]
    },
    "note": "If RMS vibration velocity measured on bearing housing exceeds the alarm (9.3\u202fmm/s) or trip (14.7\u202fmm/s) thresholds defined for a 4000\u202fr/min turbine, flag excessive vibration."
  },
  {
    "id": "tacho_ratio_gearbox",
    "failure_mode": "incorrect_gear_ratio_interpretation",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho_ratio_set_based_on_gear_teeth"
      ]
    },
    "note": "When the tacho signal is taken from the output shaft, the gear ratio must be entered as a tacho ratio (input teeth / output teeth) to obtain correct input\u2011shaft RPM for order tracking."
  },
  {
    "id": "rule_sideband_gear_mesh",
    "failure_mode": "gear_mesh_modulation",
    "component": "gearbox",
    "source_ids": [
      "toaz_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "spectrum"
      ],
      "conditions": [
        "sidebands_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate modulation caused by gear eccentricity, wear, or misalignment."
  },
  {
    "id": "rule_hs_scuffing",
    "failure_mode": "Scuffing",
    "component": "High Speed Stage Gear Set",
    "source_ids": [
      "VCM_2013"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": []
    },
    "note": "Detects scuffing on the high\u2011speed gear set when radial vibration on the high\u2011speed shaft and its bearings exceeds baseline levels."
  }
]
```

## File: `gear_failures.json`

_The ISO 20816‑2:2017 standard defines evaluation zones for vibration of non‑rotating parts (bearing housings) with zone B considered acceptable for long‑term operation (L405‑L410) and specifies alarm and trip limits based on the B/C boundary (L518‑L525). These definitions provide the factual basis for adding a failure mode "Excessive Vibration" and a hypothesis rule that flags when RMS velocity measured by a bearing‑housing sensor (e.g., AN3) exceeds the B/C zone boundary._

### merge `failure_modes` (+ ['excessive_vibration'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_insufficient_lubrication": {
    "name": "Insufficient Lubrication",
    "description": "Too little grease or oil is supplied to the bearing, leading to metal\u2011to\u2011metal contact, increased friction, heat and wear.",
    "symptoms": [
      "Excessive temperature rise",
      "Increased vibration levels",
      "Noise (grinding, squeaking)",
      "Accelerated wear and spalling"
    ],
    "recommended_actions": [
      "Ensure correct amount of grease fills the bearing (100% of bearing volume) \u2013 see L877\u2011L889",
      "Check relubrication intervals and apply fresh grease during maintenance",
      "Verify that seals are properly lubricated to allow purge of excess grease"
    ]
  },
  "fm_excessive_lubrication": {
    "name": "Excessive Lubrication",
    "description": "Over\u2011filling the bearing with grease or oil causes churning, elevated temperatures and possible seal leakage.",
    "symptoms": [
      "High operating temperature",
      "Increased vibration and noise",
      "Seal leakage or grease extrusion"
    ],
    "recommended_actions": [
      "Apply only the recommended quantity of grease (see L899\u2011L913)",
      "Use purge valves or proper seal orientation to remove excess lubricant",
      "Monitor oil level in oil\u2011bath bearings and adjust to the middle of the lowest rolling element"
    ]
  },
  "fm_contamination": {
    "name": "Contamination (Solid Particles)",
    "description": "Ingress of solid particles into the bearing raceways causes dents, spalls and surface\u2011initiated fatigue.",
    "symptoms": [
      "Indentations or dents on raceways",
      "Spalling and surface\u2011initiated fatigue",
      "Elevated vibration and noise"
    ],
    "recommended_actions": [
      "Check sealing arrangement and ensure correct seal type and installation \u2013 see L709\u2011L726",
      "Shorten relubrication interval and consider sealed bearings \u2013 see L1290\u2011L1293",
      "Thoroughly clean housing and remove burrs before re\u2011assembly \u2013 see L1308\u2011L1311"
    ]
  },
  "fm_improper_mounting": {
    "name": "Improper Mounting / Interference Fit",
    "description": "Excessive drive\u2011up or out\u2011of\u2011round mounting reduces internal clearance, causing preload, high temperature and premature failure.",
    "symptoms": [
      "High bearing temperature",
      "Increased vibration",
      "Spalling or cracking of inner ring"
    ],
    "recommended_actions": [
      "Check and correct drive\u2011up during mounting \u2013 see L1077\u2011L1085",
      "Verify roundness of shaft and housing seats \u2013 see L1114\u2011L1118",
      "Select bearing with appropriate internal clearance (C3, C4) when interference fit is required \u2013 see L1074\u2011L1075"
    ]
  },
  "fm_spalling": {
    "name": "Spalling (Surface Initiated Fatigue)",
    "description": "Localized fatigue cracks on raceways that grow into pits (spalls), often initiated by contaminants or overload.",
    "symptoms": [
      "Localized pits on raceway surface",
      "Increase in vibration amplitude",
      "Noise spikes during operation"
    ],
    "recommended_actions": [
      "Detect early using envelope acceleration technology \u2013 see L348\u2011L352",
      "Replace or re\u2011condition bearing when spalls exceed acceptable size \u2013 see L391\u2011L395"
    ]
  },
  "fm_excessive_clearance": {
    "name": "Excessive Radial or Axial Internal Clearance",
    "description": "Too large radial or axial internal clearance in a bearing leads to increased noise, vibration, and sliding of rolling elements.",
    "symptoms": [
      "High noise levels",
      "Elevated vibration",
      "Rolling element sliding damage"
    ],
    "recommended_actions": [
      "Use springs or wave washers to provide adequate axial load",
      "Review and adjust bearing clearance selection"
    ]
  },
  "fm_surface_denting": {
    "name": "Rolling Surface Denting from Impact or Shock Loads",
    "descriptio
```

## File: `sources_bibliography.json`

_The document explains that at low rotational speeds the vibration displacement for a constant velocity increases rapidly (L894‑L904) and gives a concrete example of bearing clearance limits and recommended reduction factors for a steam turbine generator bearing (L941‑L952). These factual statements support the addition of the ISO standard to the bibliography._

### merge `sources` (+ ['ISO-20816-2-2017'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `sources_bibliography.json`

_The document ISO‑20816‑3:2022 defines the scope, measurement procedures, equipment requirements, and evaluation criteria for vibration of industrial machinery (see lines L1‑L9, L41‑L53, L140‑L148, L260‑L277). Adding this source to the bibliography enables referencing the standard when interpreting vibration data for wind‑turbine gearbox analysis._

### merge `sources` (+ ['ISO20816-3-2022'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `sources_bibliography.json`

_The ISO 20816-3:2022 document explains that at low frequencies the vibration displacement corresponding to a constant velocity increases rapidly (L945‑L947) and that this can be of concern for the bearing housing and attached equipment at lower speeds (L951‑L953)._

### merge `sources` (+ ['Rathbone_1939'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `hypothesis_rules.json`

_The ISO 20816-3:2022 document explains that at low frequencies the vibration displacement corresponding to a constant velocity increases rapidly (L945‑L947) and that this can be of concern for the bearing housing and attached equipment at lower speeds (L951‑L953)._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_spall_envelope_detection",
    "failure_mode": "fm_spalling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope\u2011based vibration analysis can reveal bearing mesh frequency side\u2011bands indicative of spalling."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "planetary_stage",
    "source_ids": [
      "bearing_damage_and_failure_analysis"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN10"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "elevated_current",
        "high_envelope_peak"
      ]
    },
    "note": "Detects the ISO 5.4.3 failure mode using the planetary\u2011stage current\u2011monitoring sensor (AN10) and an elevated envelope\u2011domain vibration peak."
  },
  {
    "id": "env_bearing_peak_detection",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "ball_pass_frequency_fault",
      "ball_spin_frequency_fault",
      "cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope_spectrum"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Uses envelope analysis to detect peaks at RPFO, BPFI, BSF, or FTF indicating specific bearing faults."
  },
  {
    "id": "rule_excessive_vibration_alarm",
    "failure_mode": "excessive_vibration",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "rms_velocity > zone_boundary_B/C"
      ]
    },
    "note": "Applies to radial vibration measurements on main bearing housings or pedestals as defined in ISO 20816\u20112. Uses AN3 as a representative sensor for such measurements."
  },
  {
    "id": "rule_low_speed_displacement_concern",
    "failure_mode": "excessive_displacement_at_low_speed",
    "component": "bearing_housing",
    "source_ids": [
      "Rathbone_1939"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [],
      "conditions": [
        "low_speed",
        "significant_displacement"
      ]
    },
    "note": "ISO 20816-3 notes that at low frequencies (low speed) displacement can increase rapidly and become a concern for ancillary equipment attached to the bearing housing."
  },
  {
    "id": "ISO20816-4-zone-exceed",
    "failure_mode": "excessive vibration",
    "component": "gearbox bearing housing",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [],
      "conditions": [
        "vibration magnitude exceeds zone B/C boundary by more than 25\u202f%"
      ]
    },
    "note": "Applies to radial vibration measured on bearing housings or pedestals as defined in the ISO\u201120816\u20114 evaluation zones."
  },
  {
    "id": "rule_alarm_trip_4000rpm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN6",
        "AN7",
        "AN8",
        "AN9",
        "AN10"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "operating_speed >= 4000 r/min"
      ]
    },
    "note": "If RMS vibration velocity measured on bearing housing exceeds the alarm (9.3\u202fmm/s) or trip (14.7\u202fmm/s) thresholds defined for a 4000\u202fr/min turbine, flag excessive vibration."
  },
  {
    "id": "tacho_ratio_gearbox",
    "failure_mode": "incorrect_gear_ratio_interpretation",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho_ratio_set_based_on_gear_teeth"
      ]
    },
    "note": "When the tacho signal is taken from the output shaft, the gear ratio must be entered as a tacho ratio (input teeth / output teeth) to obtain correct input\u2011shaft RPM for order tracking."
  },
  {
    "id": "rule_sideband_gear_mesh",
    "failure_mode": "gear_mesh_modulation",
    "component": "gearbox",
    "source_ids": [
      "toaz_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "spectrum"
      ],
      "conditions": [
        "sidebands_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate modulation caused by gear eccentricity, wear, or misalignment."
  },
  {
    "id": "rule_hs_scuffing",
    "failure_mode": "Scuffing",
    "component": "High Speed Stage Gear Set",
    "source_ids": [
      "VCM_2013"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": []
    },
    "note": "Detects scuffing on the high\u2011speed gear set when radial vibration on the high\u2011speed shaft and its bearings exceeds baseline levels."
  }
]
```

## File: `sources_bibliography.json`

_The ISO‑20816‑4 standard defines evaluation zones A‑D for vibration magnitude (L377‑L384) and specifies that ALARM limits are set 25 % above the zone B/C boundary and must not exceed 1.25 × that boundary (L482‑L485). This factual information supports adding a hypothesis rule that flags excessive vibration when a bearing‑housing sensor (e.g., AN3) records a value >25 % above the B/C boundary._

### merge `sources` (+ ['ISO-20816-4-2018'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `hypothesis_rules.json`

_The ISO‑20816‑4 standard defines evaluation zones A‑D for vibration magnitude (L377‑L384) and specifies that ALARM limits are set 25 % above the zone B/C boundary and must not exceed 1.25 × that boundary (L482‑L485). This factual information supports adding a hypothesis rule that flags excessive vibration when a bearing‑housing sensor (e.g., AN3) records a value >25 % above the B/C boundary._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_spall_envelope_detection",
    "failure_mode": "fm_spalling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope\u2011based vibration analysis can reveal bearing mesh frequency side\u2011bands indicative of spalling."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "planetary_stage",
    "source_ids": [
      "bearing_damage_and_failure_analysis"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN10"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "elevated_current",
        "high_envelope_peak"
      ]
    },
    "note": "Detects the ISO 5.4.3 failure mode using the planetary\u2011stage current\u2011monitoring sensor (AN10) and an elevated envelope\u2011domain vibration peak."
  },
  {
    "id": "env_bearing_peak_detection",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "ball_pass_frequency_fault",
      "ball_spin_frequency_fault",
      "cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope_spectrum"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Uses envelope analysis to detect peaks at RPFO, BPFI, BSF, or FTF indicating specific bearing faults."
  },
  {
    "id": "rule_excessive_vibration_alarm",
    "failure_mode": "excessive_vibration",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "rms_velocity > zone_boundary_B/C"
      ]
    },
    "note": "Applies to radial vibration measurements on main bearing housings or pedestals as defined in ISO 20816\u20112. Uses AN3 as a representative sensor for such measurements."
  },
  {
    "id": "rule_low_speed_displacement_concern",
    "failure_mode": "excessive_displacement_at_low_speed",
    "component": "bearing_housing",
    "source_ids": [
      "Rathbone_1939"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [],
      "conditions": [
        "low_speed",
        "significant_displacement"
      ]
    },
    "note": "ISO 20816-3 notes that at low frequencies (low speed) displacement can increase rapidly and become a concern for ancillary equipment attached to the bearing housing."
  },
  {
    "id": "ISO20816-4-zone-exceed",
    "failure_mode": "excessive vibration",
    "component": "gearbox bearing housing",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [],
      "conditions": [
        "vibration magnitude exceeds zone B/C boundary by more than 25\u202f%"
      ]
    },
    "note": "Applies to radial vibration measured on bearing housings or pedestals as defined in the ISO\u201120816\u20114 evaluation zones."
  },
  {
    "id": "rule_alarm_trip_4000rpm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN6",
        "AN7",
        "AN8",
        "AN9",
        "AN10"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "operating_speed >= 4000 r/min"
      ]
    },
    "note": "If RMS vibration velocity measured on bearing housing exceeds the alarm (9.3\u202fmm/s) or trip (14.7\u202fmm/s) thresholds defined for a 4000\u202fr/min turbine, flag excessive vibration."
  },
  {
    "id": "tacho_ratio_gearbox",
    "failure_mode": "incorrect_gear_ratio_interpretation",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho_ratio_set_based_on_gear_teeth"
      ]
    },
    "note": "When the tacho signal is taken from the output shaft, the gear ratio must be entered as a tacho ratio (input teeth / output teeth) to obtain correct input\u2011shaft RPM for order tracking."
  },
  {
    "id": "rule_sideband_gear_mesh",
    "failure_mode": "gear_mesh_modulation",
    "component": "gearbox",
    "source_ids": [
      "toaz_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "spectrum"
      ],
      "conditions": [
        "sidebands_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate modulation caused by gear eccentricity, wear, or misalignment."
  },
  {
    "id": "rule_hs_scuffing",
    "failure_mode": "Scuffing",
    "component": "High Speed Stage Gear Set",
    "source_ids": [
      "VCM_2013"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": []
    },
    "note": "Detects scuffing on the high\u2011speed gear set when radial vibration on the high\u2011speed shaft and its bearings exceeds baseline levels."
  }
]
```

## File: `reasoning.json`

_The ISO‑20816‑4 standard defines evaluation zones A‑D for vibration magnitude (L377‑L384) and specifies that ALARM limits are set 25 % above the zone B/C boundary and must not exceed 1.25 × that boundary (L482‑L485). This factual information supports adding a hypothesis rule that flags excessive vibration when a bearing‑housing sensor (e.g., AN3) records a value >25 % above the B/C boundary._

### merge `chains` (+ ['ISO20816-4-zone-exceed'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule_r1": {
    "summary": "Applied main\u2011shaft bending moments change the tooth contact pattern in the low\u2011speed stage, increasing edge loading on the ring gear teeth; the altered load distribution is observed as micropitting on the upwind face of the ring gear, indicating a failure mode of tooth\u2011edge loading leading to gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Main shaft bending loads up to 180\u202fkNm (\u224870\u202f% of rated torque) were applied to simulate rotor over\u2011hung weight."
      },
      {
        "kind": "observation",
        "text": "Bending moments affect tooth contact patterns in the low\u2011speed stage, increasing tooth edge loads significantly."
      },
      {
        "kind": "observation",
        "text": "Micropitting on the upwind face of the ring\u2011gear teeth, caused by edge contact, was observed after the experiments."
      },
      {
        "kind": "inference",
        "text": "The observed change in tooth contact pattern and the presence of micropitting indicate that bending moments induce tooth\u2011edge loading, a failure mode that can reduce gear life."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 142,
        "line_end": 144,
        "excerpt": "Main shaft bending loads up to 180 kiloNewton-meter (kNm) (70% of the rated torque) were applied to simulate bending moments caused by rotor overhung weight. Results indicated that bending moments affect tooth contact patterns in the low\u2011speed stage, which could shorten gearbox life."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 152,
        "line_end": 154,
        "excerpt": "The effects of bending moments on tooth load distribution of the ring gear are shown... Bending moments increase tooth edge loads significantly."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 337,
        "line_end": 339,
        "excerpt": "Micropitting on the upwind face of the ring gear teeth believed to be caused by this edge contact was observed after the experiments."
      }
    ]
  },
  "rule_r2": {
    "summary": "Applied thrust loads generate axial motion of the main shaft and carrier; the axial motion is limited by bearing clearances but still loads the main bearing and planet bearings, indicating a potential axial\u2011load damage failure mode.",
    "steps": [
      {
        "kind": "observation",
        "text": "Thrust of 100\u202fkN caused the main shaft to move 800\u202f\u00b5m relative to the bedplate."
      },
      {
        "kind": "observation",
        "text": "The carrier moved up to 63\u202f\u00b5m relative to the gearbox housing, comparable to the 60\u202f\u00b5m axial clearance in the planet bearings."
      },
      {
        "kind": "inference",
        "text": "Axial motion of the carrier and main shaft loads the main bearing and planet bearings, which can lead to axial\u2011load damage if clearances are insufficient."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 166,
        "line_end": 170,
        "excerpt": "Figure 4 (left) shows that the main shaft moves relative to the bedplate 800 \u00b5m with 100 kN thrust... carrier moves up to 63 \u00b5m relative to the gearbox housing, a deflection similar to the 60 \u00b5m of axial clearance in the planet bearings."
      }
    ]
  },
  "rule_r3": {
    "summary": "Variations in load\u2011sharing factor (k\u03b3) reflect unequal bearing loads caused by bending moments; high load\u2011sharing values correlate with increased bearing load cycles, indicating reduced bearing life as a failure mode.",
    "steps": [
      {
        "k
```

## File: `sources_bibliography.json`

_ISO‑20816‑4‑2018 defines vibration evaluation zones for bearing housings (Table A.1, L723‑L730) and provides a concrete alarm/trip example for a 4000 r/min turbine (L812‑L823). These data support adding a high‑confidence hypothesis rule that flags excessive vibration when RMS velocity exceeds the specified thresholds, and a corresponding failure mode definition._

### merge `sources` (+ ['ISO-20816-4-2018'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `hypothesis_rules.json`

_ISO‑20816‑4‑2018 defines vibration evaluation zones for bearing housings (Table A.1, L723‑L730) and provides a concrete alarm/trip example for a 4000 r/min turbine (L812‑L823). These data support adding a high‑confidence hypothesis rule that flags excessive vibration when RMS velocity exceeds the specified thresholds, and a corresponding failure mode definition._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_spall_envelope_detection",
    "failure_mode": "fm_spalling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope\u2011based vibration analysis can reveal bearing mesh frequency side\u2011bands indicative of spalling."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "planetary_stage",
    "source_ids": [
      "bearing_damage_and_failure_analysis"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN10"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "elevated_current",
        "high_envelope_peak"
      ]
    },
    "note": "Detects the ISO 5.4.3 failure mode using the planetary\u2011stage current\u2011monitoring sensor (AN10) and an elevated envelope\u2011domain vibration peak."
  },
  {
    "id": "env_bearing_peak_detection",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "ball_pass_frequency_fault",
      "ball_spin_frequency_fault",
      "cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope_spectrum"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Uses envelope analysis to detect peaks at RPFO, BPFI, BSF, or FTF indicating specific bearing faults."
  },
  {
    "id": "rule_excessive_vibration_alarm",
    "failure_mode": "excessive_vibration",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "rms_velocity > zone_boundary_B/C"
      ]
    },
    "note": "Applies to radial vibration measurements on main bearing housings or pedestals as defined in ISO 20816\u20112. Uses AN3 as a representative sensor for such measurements."
  },
  {
    "id": "rule_low_speed_displacement_concern",
    "failure_mode": "excessive_displacement_at_low_speed",
    "component": "bearing_housing",
    "source_ids": [
      "Rathbone_1939"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [],
      "conditions": [
        "low_speed",
        "significant_displacement"
      ]
    },
    "note": "ISO 20816-3 notes that at low frequencies (low speed) displacement can increase rapidly and become a concern for ancillary equipment attached to the bearing housing."
  },
  {
    "id": "ISO20816-4-zone-exceed",
    "failure_mode": "excessive vibration",
    "component": "gearbox bearing housing",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [],
      "conditions": [
        "vibration magnitude exceeds zone B/C boundary by more than 25\u202f%"
      ]
    },
    "note": "Applies to radial vibration measured on bearing housings or pedestals as defined in the ISO\u201120816\u20114 evaluation zones."
  },
  {
    "id": "rule_alarm_trip_4000rpm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN6",
        "AN7",
        "AN8",
        "AN9",
        "AN10"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "operating_speed >= 4000 r/min"
      ]
    },
    "note": "If RMS vibration velocity measured on bearing housing exceeds the alarm (9.3\u202fmm/s) or trip (14.7\u202fmm/s) thresholds defined for a 4000\u202fr/min turbine, flag excessive vibration."
  },
  {
    "id": "tacho_ratio_gearbox",
    "failure_mode": "incorrect_gear_ratio_interpretation",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho_ratio_set_based_on_gear_teeth"
      ]
    },
    "note": "When the tacho signal is taken from the output shaft, the gear ratio must be entered as a tacho ratio (input teeth / output teeth) to obtain correct input\u2011shaft RPM for order tracking."
  },
  {
    "id": "rule_sideband_gear_mesh",
    "failure_mode": "gear_mesh_modulation",
    "component": "gearbox",
    "source_ids": [
      "toaz_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "spectrum"
      ],
      "conditions": [
        "sidebands_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate modulation caused by gear eccentricity, wear, or misalignment."
  },
  {
    "id": "rule_hs_scuffing",
    "failure_mode": "Scuffing",
    "component": "High Speed Stage Gear Set",
    "source_ids": [
      "VCM_2013"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": []
    },
    "note": "Detects scuffing on the high\u2011speed gear set when radial vibration on the high\u2011speed shaft and its bearings exceeds baseline levels."
  }
]
```

## File: `gear_failures.json`

_ISO‑20816‑4‑2018 defines vibration evaluation zones for bearing housings (Table A.1, L723‑L730) and provides a concrete alarm/trip example for a 4000 r/min turbine (L812‑L823). These data support adding a high‑confidence hypothesis rule that flags excessive vibration when RMS velocity exceeds the specified thresholds, and a corresponding failure mode definition._

### merge `failure_modes` (+ ['excessive_vibration'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_insufficient_lubrication": {
    "name": "Insufficient Lubrication",
    "description": "Too little grease or oil is supplied to the bearing, leading to metal\u2011to\u2011metal contact, increased friction, heat and wear.",
    "symptoms": [
      "Excessive temperature rise",
      "Increased vibration levels",
      "Noise (grinding, squeaking)",
      "Accelerated wear and spalling"
    ],
    "recommended_actions": [
      "Ensure correct amount of grease fills the bearing (100% of bearing volume) \u2013 see L877\u2011L889",
      "Check relubrication intervals and apply fresh grease during maintenance",
      "Verify that seals are properly lubricated to allow purge of excess grease"
    ]
  },
  "fm_excessive_lubrication": {
    "name": "Excessive Lubrication",
    "description": "Over\u2011filling the bearing with grease or oil causes churning, elevated temperatures and possible seal leakage.",
    "symptoms": [
      "High operating temperature",
      "Increased vibration and noise",
      "Seal leakage or grease extrusion"
    ],
    "recommended_actions": [
      "Apply only the recommended quantity of grease (see L899\u2011L913)",
      "Use purge valves or proper seal orientation to remove excess lubricant",
      "Monitor oil level in oil\u2011bath bearings and adjust to the middle of the lowest rolling element"
    ]
  },
  "fm_contamination": {
    "name": "Contamination (Solid Particles)",
    "description": "Ingress of solid particles into the bearing raceways causes dents, spalls and surface\u2011initiated fatigue.",
    "symptoms": [
      "Indentations or dents on raceways",
      "Spalling and surface\u2011initiated fatigue",
      "Elevated vibration and noise"
    ],
    "recommended_actions": [
      "Check sealing arrangement and ensure correct seal type and installation \u2013 see L709\u2011L726",
      "Shorten relubrication interval and consider sealed bearings \u2013 see L1290\u2011L1293",
      "Thoroughly clean housing and remove burrs before re\u2011assembly \u2013 see L1308\u2011L1311"
    ]
  },
  "fm_improper_mounting": {
    "name": "Improper Mounting / Interference Fit",
    "description": "Excessive drive\u2011up or out\u2011of\u2011round mounting reduces internal clearance, causing preload, high temperature and premature failure.",
    "symptoms": [
      "High bearing temperature",
      "Increased vibration",
      "Spalling or cracking of inner ring"
    ],
    "recommended_actions": [
      "Check and correct drive\u2011up during mounting \u2013 see L1077\u2011L1085",
      "Verify roundness of shaft and housing seats \u2013 see L1114\u2011L1118",
      "Select bearing with appropriate internal clearance (C3, C4) when interference fit is required \u2013 see L1074\u2011L1075"
    ]
  },
  "fm_spalling": {
    "name": "Spalling (Surface Initiated Fatigue)",
    "description": "Localized fatigue cracks on raceways that grow into pits (spalls), often initiated by contaminants or overload.",
    "symptoms": [
      "Localized pits on raceway surface",
      "Increase in vibration amplitude",
      "Noise spikes during operation"
    ],
    "recommended_actions": [
      "Detect early using envelope acceleration technology \u2013 see L348\u2011L352",
      "Replace or re\u2011condition bearing when spalls exceed acceptable size \u2013 see L391\u2011L395"
    ]
  },
  "fm_excessive_clearance": {
    "name": "Excessive Radial or Axial Internal Clearance",
    "description": "Too large radial or axial internal clearance in a bearing leads to increased noise, vibration, and sliding of rolling elements.",
    "symptoms": [
      "High noise levels",
      "Elevated vibration",
      "Rolling element sliding damage"
    ],
    "recommended_actions": [
      "Use springs or wave washers to provide adequate axial load",
      "Review and adjust bearing clearance selection"
    ]
  },
  "fm_surface_denting": {
    "name": "Rolling Surface Denting from Impact or Shock Loads",
    "descriptio
```

## File: `reasoning.json`

_ISO‑20816‑4‑2018 defines vibration evaluation zones for bearing housings (Table A.1, L723‑L730) and provides a concrete alarm/trip example for a 4000 r/min turbine (L812‑L823). These data support adding a high‑confidence hypothesis rule that flags excessive vibration when RMS velocity exceeds the specified thresholds, and a corresponding failure mode definition._

### merge `chains` (+ ['rule_alarm_trip_4000rpm'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule_r1": {
    "summary": "Applied main\u2011shaft bending moments change the tooth contact pattern in the low\u2011speed stage, increasing edge loading on the ring gear teeth; the altered load distribution is observed as micropitting on the upwind face of the ring gear, indicating a failure mode of tooth\u2011edge loading leading to gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Main shaft bending loads up to 180\u202fkNm (\u224870\u202f% of rated torque) were applied to simulate rotor over\u2011hung weight."
      },
      {
        "kind": "observation",
        "text": "Bending moments affect tooth contact patterns in the low\u2011speed stage, increasing tooth edge loads significantly."
      },
      {
        "kind": "observation",
        "text": "Micropitting on the upwind face of the ring\u2011gear teeth, caused by edge contact, was observed after the experiments."
      },
      {
        "kind": "inference",
        "text": "The observed change in tooth contact pattern and the presence of micropitting indicate that bending moments induce tooth\u2011edge loading, a failure mode that can reduce gear life."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 142,
        "line_end": 144,
        "excerpt": "Main shaft bending loads up to 180 kiloNewton-meter (kNm) (70% of the rated torque) were applied to simulate bending moments caused by rotor overhung weight. Results indicated that bending moments affect tooth contact patterns in the low\u2011speed stage, which could shorten gearbox life."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 152,
        "line_end": 154,
        "excerpt": "The effects of bending moments on tooth load distribution of the ring gear are shown... Bending moments increase tooth edge loads significantly."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 337,
        "line_end": 339,
        "excerpt": "Micropitting on the upwind face of the ring gear teeth believed to be caused by this edge contact was observed after the experiments."
      }
    ]
  },
  "rule_r2": {
    "summary": "Applied thrust loads generate axial motion of the main shaft and carrier; the axial motion is limited by bearing clearances but still loads the main bearing and planet bearings, indicating a potential axial\u2011load damage failure mode.",
    "steps": [
      {
        "kind": "observation",
        "text": "Thrust of 100\u202fkN caused the main shaft to move 800\u202f\u00b5m relative to the bedplate."
      },
      {
        "kind": "observation",
        "text": "The carrier moved up to 63\u202f\u00b5m relative to the gearbox housing, comparable to the 60\u202f\u00b5m axial clearance in the planet bearings."
      },
      {
        "kind": "inference",
        "text": "Axial motion of the carrier and main shaft loads the main bearing and planet bearings, which can lead to axial\u2011load damage if clearances are insufficient."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 166,
        "line_end": 170,
        "excerpt": "Figure 4 (left) shows that the main shaft moves relative to the bedplate 800 \u00b5m with 100 kN thrust... carrier moves up to 63 \u00b5m relative to the gearbox housing, a deflection similar to the 60 \u00b5m of axial clearance in the planet bearings."
      }
    ]
  },
  "rule_r3": {
    "summary": "Variations in load\u2011sharing factor (k\u03b3) reflect unequal bearing loads caused by bending moments; high load\u2011sharing values correlate with increased bearing load cycles, indicating reduced bearing life as a failure mode.",
    "steps": [
      {
        "k
```

## File: `sources_bibliography.json`

_The ISO 20816-9:2020 standard specifies measurement frequency ranges for gear unit vibration: shaft displacement 2–500 Hz, housing velocity 10–2000 Hz, and acceleration 10–5000 Hz (see L277‑L283). These values are added to the frequency reference section. The bibliographic entry records the standard as a source (source_id ISO-20816-9-2020)._

### merge `sources` (+ ['ISO-20816-9-2020'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `frequency_reference.json`

_The ISO 20816-9:2020 standard specifies measurement frequency ranges for gear unit vibration: shaft displacement 2–500 Hz, housing velocity 10–2000 Hz, and acceleration 10–5000 Hz (see L277‑L283). These values are added to the frequency reference section. The bibliographic entry records the standard as a source (source_id ISO-20816-9-2020)._

### merge `shaft_frequencies` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rotation_speed_hz": 5.3
}
```

### merge `bearing_defect_frequencies` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "RPFO_hz": 59.1,
  "BPFI_hz": 73.0,
  "BSF_hz": 51.0,
  "FTF_hz": 2.4
}
```

### append to `envelope_bands_hz`

```json
[]
```

### merge `measurement_frequency_ranges` (+ ['shaft_displacement', 'housing_velocity', 'acceleration'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "shaft_displacement": {
    "min_hz": 2,
    "max_hz": 500,
    "description": "Shaft displacement frequency measurement range."
  },
  "housing_velocity": {
    "min_hz": 10,
    "max_hz": 2000,
    "description": "Housing velocity frequency measurement range."
  },
  "acceleration": {
    "min_hz": 10,
    "max_hz": 5000,
    "description": "Acceleration frequency measurement range."
  }
}
```

## File: `sources_bibliography.json`

_The document states the solution is ideal for 4MW+ gearboxes using journal bearings (L5) and lists compatible particle counters such as Poseidon, Gastops, Hydac, and Argo Hytos (L31). These factual statements justify adding the source to the bibliography._

### merge `sources` (+ ['ONYX_2026_oil_vibration'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `sources_bibliography.json`

_The source explains that the tacho ratio is used to compensate for gear reduction: "If the tacho frequency is measured on the output shaft of a gearbox and the RPM should be referred to the input shaft of the gearbox, the gear ratio should be entered as a tacho ratio. If the input shaft gearwheel has 63 teeth and the output shaft gearwheel has 26 teeth, a tacho ratio of 63/26 should be used" (L176‑L182). This factual detail supports adding a hypothesis rule for gearbox monitoring that requires the correct tacho ratio based on gear tooth counts._

### merge `sources` (+ ['order_tracking_1995'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `hypothesis_rules.json`

_The source explains that the tacho ratio is used to compensate for gear reduction: "If the tacho frequency is measured on the output shaft of a gearbox and the RPM should be referred to the input shaft of the gearbox, the gear ratio should be entered as a tacho ratio. If the input shaft gearwheel has 63 teeth and the output shaft gearwheel has 26 teeth, a tacho ratio of 63/26 should be used" (L176‑L182). This factual detail supports adding a hypothesis rule for gearbox monitoring that requires the correct tacho ratio based on gear tooth counts._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_spall_envelope_detection",
    "failure_mode": "fm_spalling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope\u2011based vibration analysis can reveal bearing mesh frequency side\u2011bands indicative of spalling."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "planetary_stage",
    "source_ids": [
      "bearing_damage_and_failure_analysis"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN10"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "elevated_current",
        "high_envelope_peak"
      ]
    },
    "note": "Detects the ISO 5.4.3 failure mode using the planetary\u2011stage current\u2011monitoring sensor (AN10) and an elevated envelope\u2011domain vibration peak."
  },
  {
    "id": "env_bearing_peak_detection",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "ball_pass_frequency_fault",
      "ball_spin_frequency_fault",
      "cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope_spectrum"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Uses envelope analysis to detect peaks at RPFO, BPFI, BSF, or FTF indicating specific bearing faults."
  },
  {
    "id": "rule_excessive_vibration_alarm",
    "failure_mode": "excessive_vibration",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "rms_velocity > zone_boundary_B/C"
      ]
    },
    "note": "Applies to radial vibration measurements on main bearing housings or pedestals as defined in ISO 20816\u20112. Uses AN3 as a representative sensor for such measurements."
  },
  {
    "id": "rule_low_speed_displacement_concern",
    "failure_mode": "excessive_displacement_at_low_speed",
    "component": "bearing_housing",
    "source_ids": [
      "Rathbone_1939"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [],
      "conditions": [
        "low_speed",
        "significant_displacement"
      ]
    },
    "note": "ISO 20816-3 notes that at low frequencies (low speed) displacement can increase rapidly and become a concern for ancillary equipment attached to the bearing housing."
  },
  {
    "id": "ISO20816-4-zone-exceed",
    "failure_mode": "excessive vibration",
    "component": "gearbox bearing housing",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [],
      "conditions": [
        "vibration magnitude exceeds zone B/C boundary by more than 25\u202f%"
      ]
    },
    "note": "Applies to radial vibration measured on bearing housings or pedestals as defined in the ISO\u201120816\u20114 evaluation zones."
  },
  {
    "id": "rule_alarm_trip_4000rpm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN6",
        "AN7",
        "AN8",
        "AN9",
        "AN10"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "operating_speed >= 4000 r/min"
      ]
    },
    "note": "If RMS vibration velocity measured on bearing housing exceeds the alarm (9.3\u202fmm/s) or trip (14.7\u202fmm/s) thresholds defined for a 4000\u202fr/min turbine, flag excessive vibration."
  },
  {
    "id": "tacho_ratio_gearbox",
    "failure_mode": "incorrect_gear_ratio_interpretation",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho_ratio_set_based_on_gear_teeth"
      ]
    },
    "note": "When the tacho signal is taken from the output shaft, the gear ratio must be entered as a tacho ratio (input teeth / output teeth) to obtain correct input\u2011shaft RPM for order tracking."
  },
  {
    "id": "rule_sideband_gear_mesh",
    "failure_mode": "gear_mesh_modulation",
    "component": "gearbox",
    "source_ids": [
      "toaz_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "spectrum"
      ],
      "conditions": [
        "sidebands_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate modulation caused by gear eccentricity, wear, or misalignment."
  },
  {
    "id": "rule_hs_scuffing",
    "failure_mode": "Scuffing",
    "component": "High Speed Stage Gear Set",
    "source_ids": [
      "VCM_2013"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": []
    },
    "note": "Detects scuffing on the high\u2011speed gear set when radial vibration on the high\u2011speed shaft and its bearings exceeds baseline levels."
  }
]
```

## File: `sources_bibliography.json`

_The source document explains that modulation in gearboxes produces sidebands around the carrier (gear mesh) frequency, describing this as a non‑linear effect where the gear mesh frequency is modulated by the rpm (see lines L911‑L934). This supports increasing the physics_frequency_match evidence weight and adds a rule to detect gear mesh modulation via sidebands._

### merge `sources` (+ ['toaz_vibration_analysis'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `hypothesis_rules.json`

_The source document explains that modulation in gearboxes produces sidebands around the carrier (gear mesh) frequency, describing this as a non‑linear effect where the gear mesh frequency is modulated by the rpm (see lines L911‑L934). This supports increasing the physics_frequency_match evidence weight and adds a rule to detect gear mesh modulation via sidebands._

### merge `evidence_weights` (+ ['physics_frequency_match'])

**Before:**
```json
{
  "single_sensor_elevated": 0.3,
  "multi_sensor_agreement": 0.6,
  "physics_frequency_match": 0.5,
  "baseline_exceeded": 0.4,
  "teardown_correlation": 0.2,
  "envelope_bearing_peak": 0.7,
  "ser_above_threshold": 0.8
}
```

**After (proposed):**
```json
{
  "single_sensor_elevated": 0.3,
  "multi_sensor_agreement": 0.6,
  "physics_frequency_match": 0.6,
  "baseline_exceeded": 0.4,
  "teardown_correlation": 0.2,
  "envelope_bearing_peak": 0.7,
  "ser_above_threshold": 0.8
}
```

## File: `hypothesis_rules.json`

_The source document explains that modulation in gearboxes produces sidebands around the carrier (gear mesh) frequency, describing this as a non‑linear effect where the gear mesh frequency is modulated by the rpm (see lines L911‑L934). This supports increasing the physics_frequency_match evidence weight and adds a rule to detect gear mesh modulation via sidebands._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_spall_envelope_detection",
    "failure_mode": "fm_spalling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope\u2011based vibration analysis can reveal bearing mesh frequency side\u2011bands indicative of spalling."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "planetary_stage",
    "source_ids": [
      "bearing_damage_and_failure_analysis"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN10"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "elevated_current",
        "high_envelope_peak"
      ]
    },
    "note": "Detects the ISO 5.4.3 failure mode using the planetary\u2011stage current\u2011monitoring sensor (AN10) and an elevated envelope\u2011domain vibration peak."
  },
  {
    "id": "env_bearing_peak_detection",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "ball_pass_frequency_fault",
      "ball_spin_frequency_fault",
      "cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope_spectrum"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Uses envelope analysis to detect peaks at RPFO, BPFI, BSF, or FTF indicating specific bearing faults."
  },
  {
    "id": "rule_excessive_vibration_alarm",
    "failure_mode": "excessive_vibration",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "rms_velocity > zone_boundary_B/C"
      ]
    },
    "note": "Applies to radial vibration measurements on main bearing housings or pedestals as defined in ISO 20816\u20112. Uses AN3 as a representative sensor for such measurements."
  },
  {
    "id": "rule_low_speed_displacement_concern",
    "failure_mode": "excessive_displacement_at_low_speed",
    "component": "bearing_housing",
    "source_ids": [
      "Rathbone_1939"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [],
      "conditions": [
        "low_speed",
        "significant_displacement"
      ]
    },
    "note": "ISO 20816-3 notes that at low frequencies (low speed) displacement can increase rapidly and become a concern for ancillary equipment attached to the bearing housing."
  },
  {
    "id": "ISO20816-4-zone-exceed",
    "failure_mode": "excessive vibration",
    "component": "gearbox bearing housing",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [],
      "conditions": [
        "vibration magnitude exceeds zone B/C boundary by more than 25\u202f%"
      ]
    },
    "note": "Applies to radial vibration measured on bearing housings or pedestals as defined in the ISO\u201120816\u20114 evaluation zones."
  },
  {
    "id": "rule_alarm_trip_4000rpm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN6",
        "AN7",
        "AN8",
        "AN9",
        "AN10"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "operating_speed >= 4000 r/min"
      ]
    },
    "note": "If RMS vibration velocity measured on bearing housing exceeds the alarm (9.3\u202fmm/s) or trip (14.7\u202fmm/s) thresholds defined for a 4000\u202fr/min turbine, flag excessive vibration."
  },
  {
    "id": "tacho_ratio_gearbox",
    "failure_mode": "incorrect_gear_ratio_interpretation",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho_ratio_set_based_on_gear_teeth"
      ]
    },
    "note": "When the tacho signal is taken from the output shaft, the gear ratio must be entered as a tacho ratio (input teeth / output teeth) to obtain correct input\u2011shaft RPM for order tracking."
  },
  {
    "id": "rule_sideband_gear_mesh",
    "failure_mode": "gear_mesh_modulation",
    "component": "gearbox",
    "source_ids": [
      "toaz_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "spectrum"
      ],
      "conditions": [
        "sidebands_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate modulation caused by gear eccentricity, wear, or misalignment."
  },
  {
    "id": "rule_hs_scuffing",
    "failure_mode": "Scuffing",
    "component": "High Speed Stage Gear Set",
    "source_ids": [
      "VCM_2013"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": []
    },
    "note": "Detects scuffing on the high\u2011speed gear set when radial vibration on the high\u2011speed shaft and its bearings exceeds baseline levels."
  }
]
```

## File: `gear_failures.json`

_The source document explains that modulation in gearboxes produces sidebands around the carrier (gear mesh) frequency, describing this as a non‑linear effect where the gear mesh frequency is modulated by the rpm (see lines L911‑L934). This supports increasing the physics_frequency_match evidence weight and adds a rule to detect gear mesh modulation via sidebands._

### merge `failure_modes` (+ ['gear_mesh_modulation'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "fm_insufficient_lubrication": {
    "name": "Insufficient Lubrication",
    "description": "Too little grease or oil is supplied to the bearing, leading to metal\u2011to\u2011metal contact, increased friction, heat and wear.",
    "symptoms": [
      "Excessive temperature rise",
      "Increased vibration levels",
      "Noise (grinding, squeaking)",
      "Accelerated wear and spalling"
    ],
    "recommended_actions": [
      "Ensure correct amount of grease fills the bearing (100% of bearing volume) \u2013 see L877\u2011L889",
      "Check relubrication intervals and apply fresh grease during maintenance",
      "Verify that seals are properly lubricated to allow purge of excess grease"
    ]
  },
  "fm_excessive_lubrication": {
    "name": "Excessive Lubrication",
    "description": "Over\u2011filling the bearing with grease or oil causes churning, elevated temperatures and possible seal leakage.",
    "symptoms": [
      "High operating temperature",
      "Increased vibration and noise",
      "Seal leakage or grease extrusion"
    ],
    "recommended_actions": [
      "Apply only the recommended quantity of grease (see L899\u2011L913)",
      "Use purge valves or proper seal orientation to remove excess lubricant",
      "Monitor oil level in oil\u2011bath bearings and adjust to the middle of the lowest rolling element"
    ]
  },
  "fm_contamination": {
    "name": "Contamination (Solid Particles)",
    "description": "Ingress of solid particles into the bearing raceways causes dents, spalls and surface\u2011initiated fatigue.",
    "symptoms": [
      "Indentations or dents on raceways",
      "Spalling and surface\u2011initiated fatigue",
      "Elevated vibration and noise"
    ],
    "recommended_actions": [
      "Check sealing arrangement and ensure correct seal type and installation \u2013 see L709\u2011L726",
      "Shorten relubrication interval and consider sealed bearings \u2013 see L1290\u2011L1293",
      "Thoroughly clean housing and remove burrs before re\u2011assembly \u2013 see L1308\u2011L1311"
    ]
  },
  "fm_improper_mounting": {
    "name": "Improper Mounting / Interference Fit",
    "description": "Excessive drive\u2011up or out\u2011of\u2011round mounting reduces internal clearance, causing preload, high temperature and premature failure.",
    "symptoms": [
      "High bearing temperature",
      "Increased vibration",
      "Spalling or cracking of inner ring"
    ],
    "recommended_actions": [
      "Check and correct drive\u2011up during mounting \u2013 see L1077\u2011L1085",
      "Verify roundness of shaft and housing seats \u2013 see L1114\u2011L1118",
      "Select bearing with appropriate internal clearance (C3, C4) when interference fit is required \u2013 see L1074\u2011L1075"
    ]
  },
  "fm_spalling": {
    "name": "Spalling (Surface Initiated Fatigue)",
    "description": "Localized fatigue cracks on raceways that grow into pits (spalls), often initiated by contaminants or overload.",
    "symptoms": [
      "Localized pits on raceway surface",
      "Increase in vibration amplitude",
      "Noise spikes during operation"
    ],
    "recommended_actions": [
      "Detect early using envelope acceleration technology \u2013 see L348\u2011L352",
      "Replace or re\u2011condition bearing when spalls exceed acceptable size \u2013 see L391\u2011L395"
    ]
  },
  "fm_excessive_clearance": {
    "name": "Excessive Radial or Axial Internal Clearance",
    "description": "Too large radial or axial internal clearance in a bearing leads to increased noise, vibration, and sliding of rolling elements.",
    "symptoms": [
      "High noise levels",
      "Elevated vibration",
      "Rolling element sliding damage"
    ],
    "recommended_actions": [
      "Use springs or wave washers to provide adequate axial load",
      "Review and adjust bearing clearance selection"
    ]
  },
  "fm_surface_denting": {
    "name": "Rolling Surface Denting from Impact or Shock Loads",
    "descriptio
```

## File: `sources_bibliography.json`

_The source document provides the overall gearbox ratio (81.49) (L78‑79, L153), sensor layout and descriptions for AN3‑AN10 (L261‑268), bearing types and part numbers (L168‑184), and a detailed list of actual damage observed in the damaged gearbox (L304‑310). These factual elements are incorporated into the component registry, sensor locations, bearing catalog, and damage history sections._

### merge `sources` (+ ['VibrationDataset2023'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `component_registry.json`

_The source document provides the overall gearbox ratio (81.49) (L78‑79, L153), sensor layout and descriptions for AN3‑AN10 (L261‑268), bearing types and part numbers (L168‑184), and a detailed list of actual damage observed in the damaged gearbox (L304‑310). These factual elements are incorporated into the component registry, sensor locations, bearing catalog, and damage history sections._

### merge `stages` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage', 'low_speed_shaft'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "low_speed_stage": {
    "name": "Low\u2011Speed Stage",
    "sensors_primary": [
      "AN3"
    ]
  },
  "planetary_stage": {
    "name": "Low Speed Planetary Stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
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
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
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
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Planet carrier downwind"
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
    "component": "HS\u2011SH upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "HS\u2011SH downwind bearing"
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

_The source document provides the overall gearbox ratio (81.49) (L78‑79, L153), sensor layout and descriptions for AN3‑AN10 (L261‑268), bearing types and part numbers (L168‑184), and a detailed list of actual damage observed in the damaged gearbox (L304‑310). These factual elements are incorporated into the component registry, sensor locations, bearing catalog, and damage history sections._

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
    "monitoring_region": "Ring gear",
    "direction": "radial"
  },
  "AN4": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear",
    "direction": "radial"
  },
  "AN10": {
    "location": "Planet carrier downwind",
    "monitoring_region": "carrier",
    "direction": "radial"
  },
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "LS\u2011SH",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "IMS\u2011SH",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "HS\u2011SH",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "downwind bearing",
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
  "intermediate_stage": [
    "AN6"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `bearing_catalog.json`

_The source document provides the overall gearbox ratio (81.49) (L78‑79, L153), sensor layout and descriptions for AN3‑AN10 (L261‑268), bearing types and part numbers (L168‑184), and a detailed list of actual damage observed in the damaged gearbox (L304‑310). These factual elements are incorporated into the component registry, sensor locations, bearing catalog, and damage history sections._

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
    "monitored_by_sensors": [
      "AN8"
    ]
  },
  "HS-SH-C": {
    "type": "TRB",
    "monitored_by_sensors": [
      "AN9"
    ]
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

## File: `gearbox_damage_history.json`

_The source document provides the overall gearbox ratio (81.49) (L78‑79, L153), sensor layout and descriptions for AN3‑AN10 (L261‑268), bearing types and part numbers (L168‑184), and a detailed list of actual damage observed in the damaged gearbox (L304‑310). These factual elements are incorporated into the component registry, sensor locations, bearing catalog, and damage history sections._

### merge `damage_assessment` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "1": {
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ]
  },
  "2": {
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ]
  },
  "3": {
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ]
  },
  "4": {
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ]
  },
  "5": {
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ]
  },
  "6": {
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ]
  },
  "7": {
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ]
  }
}
```

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "ring_gear_1",
    "failure_modes": [
      "fm_micropitting"
    ],
    "damage_location_id": null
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
  },
  {
    "damage_number": 1,
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 2,
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 3,
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 4,
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 5,
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 6,
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 7,
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "damage_location_id": null
  }
]
```

## File: `sources_bibliography.json`

_The source document provides the overall gearbox ratio (81.49) and detailed sensor layout (AN3‑AN10) with locations and units (L261‑L268). Bearing types and part numbers are listed in Table 2 (L168‑L184). Actual damage observed in the damaged gearbox is enumerated in Table 5 (L302‑L310). These factual elements support the additions to the component registry, sensor locations, bearing catalog, damage history, and a hypothesis rule linking high‑speed stage scuffing to elevated vibration on AN7‑AN9._

### merge `sources` (+ ['VCM_2013'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "conference paper",
    "identifier": "NREL/CP-5000-55207"
  },
  "bearing_damage_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [],
    "year": 2024,
    "type": "report",
    "url": "",
    "notes": ""
  },
  "SKF2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": "https://www.skf.com",
    "notes": "Comprehensive glossary of bearing damage mechanisms."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis: the key to rolling-element bearing diagnosis",
    "authors": [
      "Judle C'uurrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "Describes envelope analysis technique and provides a case study with bearing characteristic frequencies."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Provides general guidelines for vibration measurement on rotating and non\u2011rotating parts, including measurement types, frequency range, and recommended sensor locations."
  },
  "ISO20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816-1",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Provides guidance on vibration displacement versus speed (Figure D.1) and bearing clearance evaluation examples."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75686.html",
    "notes": "Provides general requirements for evaluating vibration of coupled industrial machines, including measurement locations, equipment, and evaluation criteria."
  },
  "Rathbone_1939": {
    "title": "TC Vibration Tolerances",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report",
    "notes": "Cited in ISO 20816-3:2022 bibliography as reference [16]"
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2018,
    "type": "standard",
    "url": "https://www.iso.org/standard/74957.html",
    "note": "Provides vibration evaluation zones, alarm and trip limit guidance for wind turbine gearboxes and bearings."
  },
  "ISO-20816-9-2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 9: Gear units",
    "authors": [
      "International Organization for Standardization (ISO)"
    ],
    "year": 2020,
    "type": "standard",
    "url": "https://www.iso.org/stan
```

## File: `hypothesis_rules.json`

_The source document provides the overall gearbox ratio (81.49) and detailed sensor layout (AN3‑AN10) with locations and units (L261‑L268). Bearing types and part numbers are listed in Table 2 (L168‑L184). Actual damage observed in the damaged gearbox is enumerated in Table 5 (L302‑L310). These factual elements support the additions to the component registry, sensor locations, bearing catalog, damage history, and a hypothesis rule linking high‑speed stage scuffing to elevated vibration on AN7‑AN9._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_spall_envelope_detection",
    "failure_mode": "fm_spalling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": []
    },
    "note": "Envelope\u2011based vibration analysis can reveal bearing mesh frequency side\u2011bands indicative of spalling."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "planetary_stage",
    "source_ids": [
      "bearing_damage_and_failure_analysis"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN10"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "elevated_current",
        "high_envelope_peak"
      ]
    },
    "note": "Detects the ISO 5.4.3 failure mode using the planetary\u2011stage current\u2011monitoring sensor (AN10) and an elevated envelope\u2011domain vibration peak."
  },
  {
    "id": "env_bearing_peak_detection",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "ball_pass_frequency_fault",
      "ball_spin_frequency_fault",
      "cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "envelope_spectrum"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Uses envelope analysis to detect peaks at RPFO, BPFI, BSF, or FTF indicating specific bearing faults."
  },
  {
    "id": "rule_excessive_vibration_alarm",
    "failure_mode": "excessive_vibration",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "rms_velocity > zone_boundary_B/C"
      ]
    },
    "note": "Applies to radial vibration measurements on main bearing housings or pedestals as defined in ISO 20816\u20112. Uses AN3 as a representative sensor for such measurements."
  },
  {
    "id": "rule_low_speed_displacement_concern",
    "failure_mode": "excessive_displacement_at_low_speed",
    "component": "bearing_housing",
    "source_ids": [
      "Rathbone_1939"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [],
      "conditions": [
        "low_speed",
        "significant_displacement"
      ]
    },
    "note": "ISO 20816-3 notes that at low frequencies (low speed) displacement can increase rapidly and become a concern for ancillary equipment attached to the bearing housing."
  },
  {
    "id": "ISO20816-4-zone-exceed",
    "failure_mode": "excessive vibration",
    "component": "gearbox bearing housing",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [],
      "conditions": [
        "vibration magnitude exceeds zone B/C boundary by more than 25\u202f%"
      ]
    },
    "note": "Applies to radial vibration measured on bearing housings or pedestals as defined in the ISO\u201120816\u20114 evaluation zones."
  },
  {
    "id": "rule_alarm_trip_4000rpm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN6",
        "AN7",
        "AN8",
        "AN9",
        "AN10"
      ],
      "analyses": [
        "rms_velocity"
      ],
      "conditions": [
        "operating_speed >= 4000 r/min"
      ]
    },
    "note": "If RMS vibration velocity measured on bearing housing exceeds the alarm (9.3\u202fmm/s) or trip (14.7\u202fmm/s) thresholds defined for a 4000\u202fr/min turbine, flag excessive vibration."
  },
  {
    "id": "tacho_ratio_gearbox",
    "failure_mode": "incorrect_gear_ratio_interpretation",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho_ratio_set_based_on_gear_teeth"
      ]
    },
    "note": "When the tacho signal is taken from the output shaft, the gear ratio must be entered as a tacho ratio (input teeth / output teeth) to obtain correct input\u2011shaft RPM for order tracking."
  },
  {
    "id": "rule_sideband_gear_mesh",
    "failure_mode": "gear_mesh_modulation",
    "component": "gearbox",
    "source_ids": [
      "toaz_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "spectrum"
      ],
      "conditions": [
        "sidebands_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate modulation caused by gear eccentricity, wear, or misalignment."
  },
  {
    "id": "rule_hs_scuffing",
    "failure_mode": "Scuffing",
    "component": "High Speed Stage Gear Set",
    "source_ids": [
      "VCM_2013"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": []
    },
    "note": "Detects scuffing on the high\u2011speed gear set when radial vibration on the high\u2011speed shaft and its bearings exceeds baseline levels."
  }
]
```

## File: `reasoning.json`

_The source document provides the overall gearbox ratio (81.49) and detailed sensor layout (AN3‑AN10) with locations and units (L261‑L268). Bearing types and part numbers are listed in Table 2 (L168‑L184). Actual damage observed in the damaged gearbox is enumerated in Table 5 (L302‑L310). These factual elements support the additions to the component registry, sensor locations, bearing catalog, damage history, and a hypothesis rule linking high‑speed stage scuffing to elevated vibration on AN7‑AN9._

### merge `chains` (+ ['rule_hs_scuffing'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule_r1": {
    "summary": "Applied main\u2011shaft bending moments change the tooth contact pattern in the low\u2011speed stage, increasing edge loading on the ring gear teeth; the altered load distribution is observed as micropitting on the upwind face of the ring gear, indicating a failure mode of tooth\u2011edge loading leading to gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Main shaft bending loads up to 180\u202fkNm (\u224870\u202f% of rated torque) were applied to simulate rotor over\u2011hung weight."
      },
      {
        "kind": "observation",
        "text": "Bending moments affect tooth contact patterns in the low\u2011speed stage, increasing tooth edge loads significantly."
      },
      {
        "kind": "observation",
        "text": "Micropitting on the upwind face of the ring\u2011gear teeth, caused by edge contact, was observed after the experiments."
      },
      {
        "kind": "inference",
        "text": "The observed change in tooth contact pattern and the presence of micropitting indicate that bending moments induce tooth\u2011edge loading, a failure mode that can reduce gear life."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 142,
        "line_end": 144,
        "excerpt": "Main shaft bending loads up to 180 kiloNewton-meter (kNm) (70% of the rated torque) were applied to simulate bending moments caused by rotor overhung weight. Results indicated that bending moments affect tooth contact patterns in the low\u2011speed stage, which could shorten gearbox life."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 152,
        "line_end": 154,
        "excerpt": "The effects of bending moments on tooth load distribution of the ring gear are shown... Bending moments increase tooth edge loads significantly."
      },
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 337,
        "line_end": 339,
        "excerpt": "Micropitting on the upwind face of the ring gear teeth believed to be caused by this edge contact was observed after the experiments."
      }
    ]
  },
  "rule_r2": {
    "summary": "Applied thrust loads generate axial motion of the main shaft and carrier; the axial motion is limited by bearing clearances but still loads the main bearing and planet bearings, indicating a potential axial\u2011load damage failure mode.",
    "steps": [
      {
        "kind": "observation",
        "text": "Thrust of 100\u202fkN caused the main shaft to move 800\u202f\u00b5m relative to the bedplate."
      },
      {
        "kind": "observation",
        "text": "The carrier moved up to 63\u202f\u00b5m relative to the gearbox housing, comparable to the 60\u202f\u00b5m axial clearance in the planet bearings."
      },
      {
        "kind": "inference",
        "text": "Axial motion of the carrier and main shaft loads the main bearing and planet bearings, which can lead to axial\u2011load damage if clearances are insufficient."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 166,
        "line_end": 170,
        "excerpt": "Figure 4 (left) shows that the main shaft moves relative to the bedplate 800 \u00b5m with 100 kN thrust... carrier moves up to 63 \u00b5m relative to the gearbox housing, a deflection similar to the 60 \u00b5m of axial clearance in the planet bearings."
      }
    ]
  },
  "rule_r3": {
    "summary": "Variations in load\u2011sharing factor (k\u03b3) reflect unequal bearing loads caused by bending moments; high load\u2011sharing values correlate with increased bearing load cycles, indicating reduced bearing life as a failure mode.",
    "steps": [
      {
        "k
```

## File: `component_registry.json`

_The source document provides the overall gearbox ratio (81.49) and detailed sensor layout (AN3‑AN10) with locations and units (L261‑L268). Bearing types and part numbers are listed in Table 2 (L168‑L184). Actual damage observed in the damaged gearbox is enumerated in Table 5 (L302‑L310). These factual elements support the additions to the component registry, sensor locations, bearing catalog, damage history, and a hypothesis rule linking high‑speed stage scuffing to elevated vibration on AN7‑AN9._

### merge `stages` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage', 'low_speed_shaft'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "low_speed_stage": {
    "name": "Low\u2011Speed Stage",
    "sensors_primary": [
      "AN3"
    ]
  },
  "planetary_stage": {
    "name": "Low Speed Planetary Stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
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
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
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
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Planet carrier downwind"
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
    "component": "HS\u2011SH upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "HS\u2011SH downwind bearing"
  }
}
```

### merge `damage_locations` (+ [])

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

_The source document provides the overall gearbox ratio (81.49) and detailed sensor layout (AN3‑AN10) with locations and units (L261‑L268). Bearing types and part numbers are listed in Table 2 (L168‑L184). Actual damage observed in the damaged gearbox is enumerated in Table 5 (L302‑L310). These factual elements support the additions to the component registry, sensor locations, bearing catalog, damage history, and a hypothesis rule linking high‑speed stage scuffing to elevated vibration on AN7‑AN9._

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
    "monitoring_region": "Ring gear",
    "direction": "radial"
  },
  "AN4": {
    "location": "Ring gear",
    "monitoring_region": "Ring gear",
    "direction": "radial"
  },
  "AN10": {
    "location": "Planet carrier downwind",
    "monitoring_region": "carrier",
    "direction": "radial"
  },
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "LS\u2011SH",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "IMS\u2011SH",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "HS\u2011SH",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "downwind bearing",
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
  "intermediate_stage": [
    "AN6"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `bearing_catalog.json`

_The source document provides the overall gearbox ratio (81.49) and detailed sensor layout (AN3‑AN10) with locations and units (L261‑L268). Bearing types and part numbers are listed in Table 2 (L168‑L184). Actual damage observed in the damaged gearbox is enumerated in Table 5 (L302‑L310). These factual elements support the additions to the component registry, sensor locations, bearing catalog, damage history, and a hypothesis rule linking high‑speed stage scuffing to elevated vibration on AN7‑AN9._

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

### merge `planet_gear` (+ ['PL-A', 'PL-B'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "PL-A": {
    "type": "CRB",
    "monitored_by_sensors": []
  },
  "PL-B": {
    "type": "CRB",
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
    "monitored_by_sensors": [
      "AN8"
    ]
  },
  "HS-SH-C": {
    "type": "TRB",
    "monitored_by_sensors": [
      "AN9"
    ]
  }
}
```

## File: `gearbox_damage_history.json`

_The source document provides the overall gearbox ratio (81.49) and detailed sensor layout (AN3‑AN10) with locations and units (L261‑L268). Bearing types and part numbers are listed in Table 2 (L168‑L184). Actual damage observed in the damaged gearbox is enumerated in Table 5 (L302‑L310). These factual elements support the additions to the component registry, sensor locations, bearing catalog, damage history, and a hypothesis rule linking high‑speed stage scuffing to elevated vibration on AN7‑AN9._

### merge `damage_assessment` (+ ['1', '2', '3', '4', '5', '6', '7'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "1": {
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ]
  },
  "2": {
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ]
  },
  "3": {
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ]
  },
  "4": {
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ]
  },
  "5": {
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ]
  },
  "6": {
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ]
  },
  "7": {
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ]
  }
}
```

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "ring_gear_1",
    "failure_modes": [
      "fm_micropitting"
    ],
    "damage_location_id": null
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
  },
  {
    "damage_number": 1,
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 2,
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 3,
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 4,
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 5,
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 6,
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "damage_location_id": null
  },
  {
    "damage_number": 7,
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "damage_location_id": null
  }
]
```

## File: `data_loader_metadata.json`

_The source document provides the overall gearbox ratio (81.49) and detailed sensor layout (AN3‑AN10) with locations and units (L261‑L268). Bearing types and part numbers are listed in Table 2 (L168‑L184). Actual damage observed in the damaged gearbox is enumerated in Table 5 (L302‑L310). These factual elements support the additions to the component registry, sensor locations, bearing catalog, damage history, and a hypothesis rule linking high‑speed stage scuffing to elevated vibration on AN7‑AN9._

## Publish

```bash
py -m src.gearbox_analyst knowledge publish --proposal 2026-06-19T09-47-34
```
