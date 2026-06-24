# Knowledge compile proposal — review

**Proposal ID:** `2026-06-23T11-19-04`
**Created:** 2026-06-23T11:19:04.463284+00:00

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

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

## File: `reasoning.json`

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

### merge `chains` (+ ['R1'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "R1": {
    "summary": "If sensor AN7 records a sideband energy ratio (SER) above the diagnostic threshold, the high\u2011speed stage gear is likely experiencing scuffing damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Sensor AN7 (radial HSS) provides a sideband energy ratio metric (SER)."
      },
      {
        "kind": "condition_check",
        "text": "SER value exceeds the predefined fault threshold."
      },
      {
        "kind": "inference",
        "text": "Elevated SER on the high\u2011speed stage indicates gear meshing degradation, which is associated with scuffing damage on the HSS gear."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 889,
        "line_end": 891,
        "excerpt": "For gear damage detection, the sideband distributions were used to estimate the gear meshing condition and a sideband energy ratio was used to qualitatively evaluate the gear damage."
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 834,
        "line_end": 836,
        "excerpt": "Damage #1 HSS Gear Set Scuffing"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 777,
        "line_end": 785,
        "excerpt": "AN7 HSS radial"
      }
    ]
  },
  "envelope_bearing_peak_rule": {
    "summary": "The envelope analysis described in the source shows that bearing faults manifest as peaks at characteristic frequencies (RPFO, BPFI, BSF, FTF). Therefore, when envelope spectrum from any sensor exhibits such peaks, a bearing fault is inferred.",
    "steps": [
      {
        "kind": "observation",
        "text": "Envelope spectrum contains peaks at characteristic frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Peak matches RPFO, BPFI, BSF, or FTF values from source."
      },
      {
        "kind": "inference",
        "text": "Assign corresponding bearing fault failure mode with high confidence."
      }
    ],
    "source_citations": [
      {
        "source_id": "envelope_analysis_2026",
        "document": "envelope analysis.pdf",
        "line_start": 224,
        "line_end": 228,
        "excerpt": "bearing characteristic frequencies were: RPFO 59.1Hz. BPFI 73.0Hz. BSF 51.0Hz. and FTF 2.4Hz"
      }
    ]
  },
  "low_speed_displacement_concern": {
    "summary": "The ISO 20816\u20112:2017 standard explains that for a constant RMS velocity of 4.5\u202fmm/s, the associated displacement rises sharply as speed falls, especially for once\u2011per\u2011revolution components such as unbalance. This can make displacement a concern at low speeds even when velocity criteria are met, prompting the need for action if displacement becomes excessive.",
    "steps": [
      {
        "kind": "observation",
        "text": "Figure D.1 shows displacement increasing with decreasing speed for a constant RMS velocity (L896\u2011L898)."
      },
      {
        "kind": "observation",
        "text": "The text notes that dynamic forces may be acceptable but displacement can be of concern for ancillary equipment at lower speeds (L902\u2011L904)."
      },
      {
        "kind": "condition_check",
        "text": "If significant vibration velocities are recorded at low speed and are outside normal ranges, action is required (L909\u2011L912)."
      },
      {
        "kind": "inference",
        "text": "Therefore, a rule linking low\u2011speed high displacement to potential bearing housing issues is justified."
      }
    ],
    "source_citations": [
      {
        "source_id": "ISO-20816-2-2017",
        "document": "ISO-20816-2-2017.pdf",
        "line_start": 894,
        "line_end": 902,
        "excerpt": "Figure D.1 ... shows how a constant velocity transposes to displacement at different speeds and demonstrates how a constant velocity criterion can lead to a pro
```

## File: `sources_bibliography.json`

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `hypothesis_rules.json`

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

### append to `hypothesis_rules`

```json
[
  {
    "rule_id": "R1",
    "description": "Elevated SER on AN7 indicates scuffing of the high\u2011speed stage gear."
  },
  {
    "id": "HR_BearingH_WaveletEnvelope",
    "failure_mode": "Bearing H Fretting Corrosion",
    "component": "Bearing H",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at ball pass frequency (BPFI) around 218\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensor AN3 shows a clear BPFI peak indicating bearing H defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3475,
        "line_end": 3479,
        "excerpt": "Using the wavelet enveloping technique ... vibration data of the tested gearbox ... sensor AN3 (close to bearing H) ... bearing H is considered defective."
      }
    ]
  },
  {
    "id": "HR_BearingD_WaveletEnvelope",
    "failure_mode": "Bearing D Assembly Damage",
    "component": "Bearing D",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN8"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at BPFI around 345\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensors AN6 and AN8 shows BPFI peak indicating bearing D defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3503,
        "line_end": 3505,
        "excerpt": "Figure 7.7 shows the wavelet enveloping spectrum of data measured by sensor AN6 (adjacent to bearing D) ... bearing D fBPFI identified."
      }
    ]
  },
  {
    "id": "planetary_divisible_by_three_fault_pattern",
    "failure_mode": "Gear tooth scuffing",
    "component": "planetary_stage",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "spectral",
        "sideband"
      ],
      "conditions": [
        "tooth_number_divisible_by_three"
      ]
    },
    "note": "Fault pattern repeats every third tooth on all three planets because all planetary component tooth counts are divisible by three."
  },
  {
    "id": "envelope_bearing_peak_rule",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "bearing_ball_fault",
      "bearing_cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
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
        "envelope"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Detects bearing faults when envelope spectrum shows peaks at RPFO, BPFI, BSF, or FTF."
  },
  {
    "id": "low_speed_displacement_concern",
    "failure_mode": "excessive_bearing_housing_displacement",
    "component": "bearing_housing",
    "source_ids": [
      "ISO-20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "velocity_transducer",
        "displacement_calculation"
      ],
      "conditions": [
        "low_rotational_speed",
        "constant_rms_velocity"
      ]
    },
    "note": "Rule captures the situation described where a constant RMS velocity yields increasing displacement as speed drops, potentially endangering ancillary equipment."
  },
  {
    "id": "ims_weak_signature_an6",
    "failure_mode": "IMS gear mesh damage",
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
        "RMS"
      ],
      "conditions": [
        "weak single-file vibration signature"
      ]
    },
    "note": "Round-robin studies reported weak signatures on AN6 for intermediate-speed gear mesh damage."
  },
  {
    "id": "hs_scuffing_harmonics_an7",
    "failure_mode": "High-speed stage scuffing",
    "component": "high_speed_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN9"
      ],
      "analyses": [
        "Spectral",
        "Envelope"
      ],
      "conditions": [
        "elevated gear mesh harmonics near 660\u202fHz",
        "sideband energy ratio growth"
      ]
    },
    "note": "High\u2011speed scuffing is associated with elevated mesh harmonics near 660\u202fHz on AN7 and envelope peaks on AN9 for bearing defects."
  },
  {
    "id": "tacho_ratio_gearbox_input_speed",
    "failure_mode": "gear_ratio_mismatch",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "tacho"
      ],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho measured on output shaft"
      ]
    },
    "note": "Use tacho ratio of input teeth/output teeth (63/26) to convert output RPM to input RPM."
  }
]
```

## File: `component_registry.json`

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

### merge `stages` (+ ['stage_ls', 'stage_ims', 'stage_hss'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": {
    "name": "Low speed planetary stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "stage_ims": {
    "name": "Intermediate speed stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "stage_hss": {
    "name": "High speed stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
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
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "low_speed_stage": {
    "name": "Low\u2011speed stage (LS)",
    "sensors_primary": []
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
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Carrier downwind bearing"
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
    "component_id": "HSS_pinion",
    "verified_failures": [
      "Gear tooth failure"
    ]
  },
  "damage_2": {
    "component_id": "HSS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_3": {
    "component_id": "ISS_gear",
    "verified_failures": [
      "Early gear failure"
    ]
  },
  "damage_4": {
    "component_id": "ISS_upwind_bearing",
    "verified_failures": [
      "Inner race fault"
    ]
  },
  "damage_5": {
    "component_id": "ISS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_6": {
    "component_id": "intermediate_shaft_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_7": {
    "component_id": "high_speed_shaft_downwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_8": {
    "component_id": "planet_carrier_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_OUTER_RACE"
    ]
  }
}
```

## File: `sensor_locations.json`

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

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
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "Low\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "Intermediate\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "High\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "High\u2011Speed Shaft upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "High\u2011Speed Shaft downwind bearing",
    "direction": "radial"
  },
  "AN10": {
    "location": "Carrier downwind bearing",
    "monitoring_region": "Planet carrier downwind bearing",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ ['stage_ls', 'stage_ims', 'stage_hss'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": [
    "AN3",
    "AN4",
    "AN5",
    "AN10"
  ],
  "stage_ims": [
    "AN6"
  ],
  "stage_hss": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "low_speed_stage": [
    "AN5"
  ],
  "bearing_H_stage": [
    "AN3"
  ],
  "bearing_D_stage": [
    "AN6"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `gearbox_kinematics.json`

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

### merge `sensor_to_stage_mapping` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": "stage_ls",
  "AN4": "stage_ls",
  "AN5": "stage_ls",
  "AN6": "stage_ims",
  "AN7": "stage_hss",
  "AN8": "stage_hss",
  "AN9": "stage_hss",
  "AN10": "stage_ls"
}
```

## File: `gearbox_structure.json`

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

### merge `stages` (+ ['stage_ls', 'stage_ims', 'stage_hss'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": {
    "components": [
      "Ring gear",
      "Low speed shaft",
      "Planet carrier"
    ]
  },
  "stage_ims": {
    "components": [
      "Intermediate gear",
      "Intermediate shaft"
    ]
  },
  "stage_hss": {
    "components": [
      "High speed gear",
      "High speed shaft",
      "HSS bearings"
    ]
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
  "AN3": "stage_ls",
  "AN4": "stage_ls",
  "AN5": "stage_ls",
  "AN6": "stage_ims",
  "AN7": "stage_hss",
  "AN8": "stage_hss",
  "AN9": "stage_hss",
  "AN10": "stage_ls"
}
```

### merge `reasoning_rules` (+ ['R1'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "R1": "Elevated SER on AN7 indicates HSS gear scuffing."
}
```

## File: `bearing_catalog.json`

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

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
  },
  "HS_Bearing_1": {
    "type": "roller bearing",
    "monitored_by_sensors": [
      "AN9"
    ]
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

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

### merge `damage_assessment` (+ ['damage_1', 'damage_2', 'damage_3'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "damage_1": {
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 31.4\u202f% (healthy) vs 223.5\u202f% (faulty)."
  },
  "damage_2": {
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 107.7\u202f%."
  },
  "damage_3": {
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "severity": "Moderate",
    "rationale": "Sideband energy ratio increased to 43.7\u202f%."
  },
  "damage_4": {
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 237.5\u202f%."
  },
  "damage_5": {
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "severity": "Severe",
    "rationale": "Wavelet envelope peak at BPFI on sensor AN3."
  },
  "damage_6": {
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "severity": "Moderate",
    "rationale": "Wavelet envelope peak at BPFI on sensor AN6."
  },
  "damage_7": {
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "severity": "Severe",
    "rationale": "Not identified by vibration analysis."
  },
  "damage_8": {
    "component": "Bearing A1",
    "failure_modes": [
      "Overheating"
    ],
    "severity": "Severe",
    "rationale": "Not identified by vibration analysis."
  }
}
```

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "comp_hss_gear",
    "failure_modes": [
      "fm_scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "bearing_HSS_downwind",
    "failure_modes": [
      "fm_overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "stage_ims",
    "failure_modes": [
      "fm_fretting_corrosion"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 1,
    "component": "high_speed_shaft_pinion",
    "failure_modes": [
      "FM_GEAR_SCUFFING"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "intermediate_speed_shaft_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "high_speed_shaft_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "ring_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "sun_pinion",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 6,
    "component": "intermediate_shaft_upwind_bearing",
    "failure_modes": [
      "FM_BEARING_INNER_RACE"
    ],
    "damage_location_id": "damage_6"
  },
  {
    "damage_number": 7,
    "component": "high_speed_shaft_downwind_bearing",
    "failure_modes": [
      "FM_BEARING_INNER_RACE"
    ],
    "damage_location_id": "damage_7"
  },
  {
    "damage_number": 8,
    "component": "planet_carrier_upwind_bearing",
    "failure_modes": [
      "FM_BEARING_OUTER_RACE"
    ],
    "damage_location_id": "damage_8"
  },
  {
    "damage_number": 1,
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "IMS\u2011SH downwind bearings",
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

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

## File: `frequency_reference.json`

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

### merge `operating_points` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "1500_rpm": {
    "speed_hz": 25
  },
  "1800_rpm": {
    "speed_hz": 30
  },
  "3000_rpm": {
    "speed_hz": 50
  },
  "3600_rpm": {
    "speed_hz": 60
  }
}
```

### merge `shaft_frequencies` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "1500_rpm": 25,
  "1800_rpm": 30,
  "3000_rpm": 50,
  "3600_rpm": 60,
  "measurement_range_hz": [
    2,
    500
  ],
  "note": "Shaft displacement frequency measurement range (2\u202fHz to at least 500\u202fHz) as specified in ISO\u202f20816\u20119:2020, \u00a75.2 L277\u2011L280."
}
```

### merge `gear_mesh_frequencies` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "planet_ring": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    },
    "sun_planet": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    }
  },
  "intermediate_stage": {
    "sun_shaft_intermediate": {
      "hz_1800rpm": 10350.0,
      "hz_1200rpm": 172.5
    }
  },
  "high_speed_stage": {
    "intermediate_hss": {
      "hz_1800rpm": 39600.0,
      "hz_1200rpm": 660.0
    }
  },
  "fHS_Mesh": {
    "description": "High\u2011speed stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3271,
        "line_end": 3284,
        "excerpt": "fHS_Mesh, fHS_Mesh+f2, fHS_Mesh-f2, ... 2*fHS_Mesh"
      }
    ]
  },
  "fINT_Mesh": {
    "description": "Intermediate stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3284,
        "line_end": 3288,
        "excerpt": "fINT_Mesh, fINT_Mesh+f2, fINT_Mesh"
      }
    ]
  },
  "ISS_gear": {
    "GMF": 1200
  },
  "HSS_gear": {
    "GMF": 1800
  },
  "high_speed_stage_GMF": 660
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
  "HSS_A1": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45,
    "roller_defect_hz_1800rpm": 10.44,
    "outer_race_hz_1800rpm": 12.7,
    "inner_race_hz_1800rpm": 15.3
  },
  "HSS_A2": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "HSS_B": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "intermediate_shaft_upwind_BPFI": {
    "frequency_hz": 73,
    "description": "Ball Pass Frequency Inner race for intermediate shaft upwind bearing"
  },
  "high_speed_shaft_downwind_BPFI": {
    "frequency_hz": 345,
    "description": "Ball Pass Frequency Inner race for high speed shaft downwind bearing"
  },
  "planet_carrier_upwind_BPFO": {
    "frequency_hz": null,
    "description": "Ball Pass Frequency Outer race for planet carrier upwind bearing (frequency not explicitly given)"
  },
  "ISS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "ISS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  }
}
```

### append to `envelope_bands_hz`

```json
[]
```

## File: `analysis_tool_catalog.json`

_The graph links each accelerometer (AN3‑AN10) to the gearbox component it monitors, the diagnostic metrics it provides, and the failure modes those metrics can reveal. This structure enables automated reasoning (e.g., rule R1) to infer component damage from sensor data, supporting condition‑based maintenance for wind‑turbine gearboxes._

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
  },
  "sideband_kurtosis": {
    "id": "sideband_kurtosis",
    "name": "Sideband & Kurtosis Analyzer",
    "domain": "frequency_domain"
  },
  "envelope_detection": {
    "id": "envelope_detection",
    "name": "Envelope Detector",
    "domain": "time_domain"
  },
  "envelope": {
    "id": "envelope",
    "name": "Envelope Analysis",
    "domain": "frequency_domain"
  }
}
```

### append to `screening_sequence`

```json
[
  "rms",
  "envelope_detection",
  "sideband_kurtosis",
  "rms",
  "envelope"
]
```

## File: `gear_failures.json`

_The document provides explicit gear mesh frequencies for planetary, intermediate, and high‑speed stages (L1159‑L1165), bearing defect frequencies (L1179‑L1208), sensor usage for planetary (AN3, AN4) and high‑speed stages (AN6, AN7) (L1261‑L1266, L1650‑L1653), and damage observations such as severe scuffing on the HSGM pinion (L1266), ring‑gear scuffing (L1322‑L1324), and fretting corrosion on the sun pinion (L1325‑L1326). These facts were extracted to update the component registry, sensor locations, frequency references, and failure‑mode catalog._

### merge `failure_modes` (+ ['scuffing', 'fretting_corrosion', 'polishing_wear'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `component_registry.json`

_The document provides explicit gear mesh frequencies for planetary, intermediate, and high‑speed stages (L1159‑L1165), bearing defect frequencies (L1179‑L1208), sensor usage for planetary (AN3, AN4) and high‑speed stages (AN6, AN7) (L1261‑L1266, L1650‑L1653), and damage observations such as severe scuffing on the HSGM pinion (L1266), ring‑gear scuffing (L1322‑L1324), and fretting corrosion on the sun pinion (L1325‑L1326). These facts were extracted to update the component registry, sensor locations, frequency references, and failure‑mode catalog._

### merge `stages` (+ ['planetary_stage', 'high_speed_stage', 'intermediate_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": {
    "name": "Low speed planetary stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "stage_ims": {
    "name": "Intermediate speed stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "stage_hss": {
    "name": "High speed stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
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
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "low_speed_stage": {
    "name": "Low\u2011speed stage (LS)",
    "sensors_primary": []
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
    ]
  }
}
```

### merge `sensor_registry` (+ ['AN3', 'AN4', 'AN6', 'AN7'])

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
    "component": "HS\u2011SH upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "HS\u2011SH downwind bearing"
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Carrier downwind bearing"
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
    "component_id": "HSS_pinion",
    "verified_failures": [
      "Gear tooth failure"
    ]
  },
  "damage_2": {
    "component_id": "HSS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_3": {
    "component_id": "ISS_gear",
    "verified_failures": [
      "Early gear failure"
    ]
  },
  "damage_4": {
    "component_id": "ISS_upwind_bearing",
    "verified_failures": [
      "Inner race fault"
    ]
  },
  "damage_5": {
    "component_id": "ISS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_6": {
    "component_id": "intermediate_shaft_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_7": {
    "component_id": "high_speed_shaft_downwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_8": {
    "component_id": "planet_carrier_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_OUTER_RACE"
    ]
  }
}
```

## File: `sensor_locations.json`

_The document provides explicit gear mesh frequencies for planetary, intermediate, and high‑speed stages (L1159‑L1165), bearing defect frequencies (L1179‑L1208), sensor usage for planetary (AN3, AN4) and high‑speed stages (AN6, AN7) (L1261‑L1266, L1650‑L1653), and damage observations such as severe scuffing on the HSGM pinion (L1266), ring‑gear scuffing (L1322‑L1324), and fretting corrosion on the sun pinion (L1325‑L1326). These facts were extracted to update the component registry, sensor locations, frequency references, and failure‑mode catalog._

### merge `sensors` (+ ['AN3', 'AN4', 'AN6', 'AN7'])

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
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "Low\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "Intermediate\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "High\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "High\u2011Speed Shaft upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "High\u2011Speed Shaft downwind bearing",
    "direction": "radial"
  },
  "AN10": {
    "location": "Carrier downwind bearing",
    "monitoring_region": "Planet carrier downwind bearing",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ ['planetary_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": [
    "AN3",
    "AN4",
    "AN5",
    "AN10"
  ],
  "stage_ims": [
    "AN6"
  ],
  "stage_hss": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "low_speed_stage": [
    "AN5"
  ],
  "bearing_H_stage": [
    "AN3"
  ],
  "bearing_D_stage": [
    "AN6"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `frequency_reference.json`

_The document provides explicit gear mesh frequencies for planetary, intermediate, and high‑speed stages (L1159‑L1165), bearing defect frequencies (L1179‑L1208), sensor usage for planetary (AN3, AN4) and high‑speed stages (AN6, AN7) (L1261‑L1266, L1650‑L1653), and damage observations such as severe scuffing on the HSGM pinion (L1266), ring‑gear scuffing (L1322‑L1324), and fretting corrosion on the sun pinion (L1325‑L1326). These facts were extracted to update the component registry, sensor locations, frequency references, and failure‑mode catalog._

### merge `gear_mesh_frequencies` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "planet_ring": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    },
    "sun_planet": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    }
  },
  "intermediate_stage": {
    "sun_shaft_intermediate": {
      "hz_1800rpm": 10350.0,
      "hz_1200rpm": 172.5
    }
  },
  "high_speed_stage": {
    "intermediate_hss": {
      "hz_1800rpm": 39600.0,
      "hz_1200rpm": 660.0
    }
  },
  "fHS_Mesh": {
    "description": "High\u2011speed stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3271,
        "line_end": 3284,
        "excerpt": "fHS_Mesh, fHS_Mesh+f2, fHS_Mesh-f2, ... 2*fHS_Mesh"
      }
    ]
  },
  "fINT_Mesh": {
    "description": "Intermediate stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3284,
        "line_end": 3288,
        "excerpt": "fINT_Mesh, fINT_Mesh+f2, fINT_Mesh"
      }
    ]
  },
  "ISS_gear": {
    "GMF": 1200
  },
  "HSS_gear": {
    "GMF": 1800
  },
  "high_speed_stage_GMF": 660
}
```

### merge `bearing_defect_frequencies` (+ ['HSS_A1', 'HSS_A2', 'HSS_B'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HSS_A1": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45,
    "roller_defect_hz_1800rpm": 10.44,
    "outer_race_hz_1800rpm": 12.7,
    "inner_race_hz_1800rpm": 15.3
  },
  "HSS_A2": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "HSS_B": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "intermediate_shaft_upwind_BPFI": {
    "frequency_hz": 73,
    "description": "Ball Pass Frequency Inner race for intermediate shaft upwind bearing"
  },
  "high_speed_shaft_downwind_BPFI": {
    "frequency_hz": 345,
    "description": "Ball Pass Frequency Inner race for high speed shaft downwind bearing"
  },
  "planet_carrier_upwind_BPFO": {
    "frequency_hz": null,
    "description": "Ball Pass Frequency Outer race for planet carrier upwind bearing (frequency not explicitly given)"
  },
  "ISS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "ISS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  }
}
```

## File: `gear_failures.json`

_The document reports that most bearings showed damage (L2029‑L2030) and specifies inner‑race fault frequencies of 73 Hz for the intermediate shaft upwind bearing and 345 Hz for the high‑speed shaft downwind bearing (L2400‑L2405). It also notes outer‑race damage on the planet‑carrier upwind bearing (L2426‑L2428). Gear damage is described: severe scuffing on the high‑speed shaft pinion and gear, severe fretting corrosion and scuffing on the intermediate‑speed shaft gear, and scuffing/corrosion on the ring gear and sun pinion (L2276‑L2278, L2503‑L2505). Sensor AN6 is identified as monitoring the intermediate speed shaft radial bearing (L2062). These observations are used to add failure modes, bearing catalog entries, frequency references, component registry details, sensor locations, and a structured damage history._

### merge `failure_modes` (+ ['FM_BEARING_INNER_RACE', 'FM_BEARING_OUTER_RACE', 'FM_GEAR_SCUFFING', 'FM_GEAR_FRETTING_CORROSION'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `component_registry.json`

_The document reports that most bearings showed damage (L2029‑L2030) and specifies inner‑race fault frequencies of 73 Hz for the intermediate shaft upwind bearing and 345 Hz for the high‑speed shaft downwind bearing (L2400‑L2405). It also notes outer‑race damage on the planet‑carrier upwind bearing (L2426‑L2428). Gear damage is described: severe scuffing on the high‑speed shaft pinion and gear, severe fretting corrosion and scuffing on the intermediate‑speed shaft gear, and scuffing/corrosion on the ring gear and sun pinion (L2276‑L2278, L2503‑L2505). Sensor AN6 is identified as monitoring the intermediate speed shaft radial bearing (L2062). These observations are used to add failure modes, bearing catalog entries, frequency references, component registry details, sensor locations, and a structured damage history._

### merge `stages` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage', 'low_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": {
    "name": "Low speed planetary stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "stage_ims": {
    "name": "Intermediate speed stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "stage_hss": {
    "name": "High speed stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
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
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "low_speed_stage": {
    "name": "Low\u2011speed stage (LS)",
    "sensors_primary": []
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
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Carrier downwind bearing"
  }
}
```

### merge `damage_locations` (+ ['damage_1', 'damage_2', 'damage_3', 'damage_4', 'damage_5', 'damage_6', 'damage_7', 'damage_8'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "damage_1": {
    "component_id": "HSS_pinion",
    "verified_failures": [
      "Gear tooth failure"
    ]
  },
  "damage_2": {
    "component_id": "HSS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_3": {
    "component_id": "ISS_gear",
    "verified_failures": [
      "Early gear failure"
    ]
  },
  "damage_4": {
    "component_id": "ISS_upwind_bearing",
    "verified_failures": [
      "Inner race fault"
    ]
  },
  "damage_5": {
    "component_id": "ISS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_6": {
    "component_id": "intermediate_shaft_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_7": {
    "component_id": "high_speed_shaft_downwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_8": {
    "component_id": "planet_carrier_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_OUTER_RACE"
    ]
  }
}
```

## File: `sensor_locations.json`

_The document reports that most bearings showed damage (L2029‑L2030) and specifies inner‑race fault frequencies of 73 Hz for the intermediate shaft upwind bearing and 345 Hz for the high‑speed shaft downwind bearing (L2400‑L2405). It also notes outer‑race damage on the planet‑carrier upwind bearing (L2426‑L2428). Gear damage is described: severe scuffing on the high‑speed shaft pinion and gear, severe fretting corrosion and scuffing on the intermediate‑speed shaft gear, and scuffing/corrosion on the ring gear and sun pinion (L2276‑L2278, L2503‑L2505). Sensor AN6 is identified as monitoring the intermediate speed shaft radial bearing (L2062). These observations are used to add failure modes, bearing catalog entries, frequency references, component registry details, sensor locations, and a structured damage history._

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
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "Low\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "Intermediate\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "High\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "High\u2011Speed Shaft upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "High\u2011Speed Shaft downwind bearing",
    "direction": "radial"
  },
  "AN10": {
    "location": "Carrier downwind bearing",
    "monitoring_region": "Planet carrier downwind bearing",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage', 'low_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": [
    "AN3",
    "AN4",
    "AN5",
    "AN10"
  ],
  "stage_ims": [
    "AN6"
  ],
  "stage_hss": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "low_speed_stage": [
    "AN5"
  ],
  "bearing_H_stage": [
    "AN3"
  ],
  "bearing_D_stage": [
    "AN6"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `bearing_catalog.json`

_The document reports that most bearings showed damage (L2029‑L2030) and specifies inner‑race fault frequencies of 73 Hz for the intermediate shaft upwind bearing and 345 Hz for the high‑speed shaft downwind bearing (L2400‑L2405). It also notes outer‑race damage on the planet‑carrier upwind bearing (L2426‑L2428). Gear damage is described: severe scuffing on the high‑speed shaft pinion and gear, severe fretting corrosion and scuffing on the intermediate‑speed shaft gear, and scuffing/corrosion on the ring gear and sun pinion (L2276‑L2278, L2503‑L2505). Sensor AN6 is identified as monitoring the intermediate speed shaft radial bearing (L2062). These observations are used to add failure modes, bearing catalog entries, frequency references, component registry details, sensor locations, and a structured damage history._

### merge `intermediate_speed_shaft_upwind` (+ ['PLC-A'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "PLC-A": {
    "type": "radial",
    "monitored_by_sensors": [
      "AN6"
    ]
  }
}
```

### merge `high_speed_shaft_downwind` (+ ['PLC-B'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "PLC-B": {
    "type": "radial",
    "monitored_by_sensors": [
      "AN7"
    ]
  }
}
```

### merge `planet_carrier_upwind` (+ ['PLC-C'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "PLC-C": {
    "type": "radial",
    "monitored_by_sensors": [
      "AN10"
    ]
  }
}
```

## File: `gearbox_damage_history.json`

_The document reports that most bearings showed damage (L2029‑L2030) and specifies inner‑race fault frequencies of 73 Hz for the intermediate shaft upwind bearing and 345 Hz for the high‑speed shaft downwind bearing (L2400‑L2405). It also notes outer‑race damage on the planet‑carrier upwind bearing (L2426‑L2428). Gear damage is described: severe scuffing on the high‑speed shaft pinion and gear, severe fretting corrosion and scuffing on the intermediate‑speed shaft gear, and scuffing/corrosion on the ring gear and sun pinion (L2276‑L2278, L2503‑L2505). Sensor AN6 is identified as monitoring the intermediate speed shaft radial bearing (L2062). These observations are used to add failure modes, bearing catalog entries, frequency references, component registry details, sensor locations, and a structured damage history._

### merge `damage_assessment` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "damage_1": {
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 31.4\u202f% (healthy) vs 223.5\u202f% (faulty)."
  },
  "damage_2": {
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 107.7\u202f%."
  },
  "damage_3": {
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "severity": "Moderate",
    "rationale": "Sideband energy ratio increased to 43.7\u202f%."
  },
  "damage_4": {
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 237.5\u202f%."
  },
  "damage_5": {
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "severity": "Severe",
    "rationale": "Wavelet envelope peak at BPFI on sensor AN3."
  },
  "damage_6": {
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "severity": "Moderate",
    "rationale": "Wavelet envelope peak at BPFI on sensor AN6."
  },
  "damage_7": {
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "severity": "Severe",
    "rationale": "Not identified by vibration analysis."
  },
  "damage_8": {
    "component": "Bearing A1",
    "failure_modes": [
      "Overheating"
    ],
    "severity": "Severe",
    "rationale": "Not identified by vibration analysis."
  }
}
```

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "comp_hss_gear",
    "failure_modes": [
      "fm_scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "bearing_HSS_downwind",
    "failure_modes": [
      "fm_overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "stage_ims",
    "failure_modes": [
      "fm_fretting_corrosion"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 1,
    "component": "high_speed_shaft_pinion",
    "failure_modes": [
      "FM_GEAR_SCUFFING"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "intermediate_speed_shaft_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "high_speed_shaft_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "ring_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "sun_pinion",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 6,
    "component": "intermediate_shaft_upwind_bearing",
    "failure_modes": [
      "FM_BEARING_INNER_RACE"
    ],
    "damage_location_id": "damage_6"
  },
  {
    "damage_number": 7,
    "component": "high_speed_shaft_downwind_bearing",
    "failure_modes": [
      "FM_BEARING_INNER_RACE"
    ],
    "damage_location_id": "damage_7"
  },
  {
    "damage_number": 8,
    "component": "planet_carrier_upwind_bearing",
    "failure_modes": [
      "FM_BEARING_OUTER_RACE"
    ],
    "damage_location_id": "damage_8"
  },
  {
    "damage_number": 1,
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "IMS\u2011SH downwind bearings",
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

## File: `frequency_reference.json`

_The document reports that most bearings showed damage (L2029‑L2030) and specifies inner‑race fault frequencies of 73 Hz for the intermediate shaft upwind bearing and 345 Hz for the high‑speed shaft downwind bearing (L2400‑L2405). It also notes outer‑race damage on the planet‑carrier upwind bearing (L2426‑L2428). Gear damage is described: severe scuffing on the high‑speed shaft pinion and gear, severe fretting corrosion and scuffing on the intermediate‑speed shaft gear, and scuffing/corrosion on the ring gear and sun pinion (L2276‑L2278, L2503‑L2505). Sensor AN6 is identified as monitoring the intermediate speed shaft radial bearing (L2062). These observations are used to add failure modes, bearing catalog entries, frequency references, component registry details, sensor locations, and a structured damage history._

### merge `bearing_defect_frequencies` (+ ['intermediate_shaft_upwind_BPFI', 'high_speed_shaft_downwind_BPFI', 'planet_carrier_upwind_BPFO'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HSS_A1": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45,
    "roller_defect_hz_1800rpm": 10.44,
    "outer_race_hz_1800rpm": 12.7,
    "inner_race_hz_1800rpm": 15.3
  },
  "HSS_A2": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "HSS_B": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "intermediate_shaft_upwind_BPFI": {
    "frequency_hz": 73,
    "description": "Ball Pass Frequency Inner race for intermediate shaft upwind bearing"
  },
  "high_speed_shaft_downwind_BPFI": {
    "frequency_hz": 345,
    "description": "Ball Pass Frequency Inner race for high speed shaft downwind bearing"
  },
  "planet_carrier_upwind_BPFO": {
    "frequency_hz": null,
    "description": "Ball Pass Frequency Outer race for planet carrier upwind bearing (frequency not explicitly given)"
  },
  "ISS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "ISS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  }
}
```

## File: `hypothesis_rules.json`

_The source document provides explicit tables of damage components and failure modes (L3519‑L3525), sideband energy ratios confirming gear defects (L3428‑L3431), wavelet envelope analyses identifying bearing H and D defects via sensors AN3, AN6 and AN8 (L3475‑L3479, L3503‑L3505), and definitions of gear mesh frequencies fHS_Mesh and fINT_Mesh (L3271‑L3288). These facts are incorporated into the updated failure modes, bearing catalog, damage history, sensor locations, hypothesis rules, and frequency references._

### append to `hypothesis_rules`

```json
[
  {
    "rule_id": "R1",
    "description": "Elevated SER on AN7 indicates scuffing of the high\u2011speed stage gear."
  },
  {
    "id": "HR_BearingH_WaveletEnvelope",
    "failure_mode": "Bearing H Fretting Corrosion",
    "component": "Bearing H",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at ball pass frequency (BPFI) around 218\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensor AN3 shows a clear BPFI peak indicating bearing H defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3475,
        "line_end": 3479,
        "excerpt": "Using the wavelet enveloping technique ... vibration data of the tested gearbox ... sensor AN3 (close to bearing H) ... bearing H is considered defective."
      }
    ]
  },
  {
    "id": "HR_BearingD_WaveletEnvelope",
    "failure_mode": "Bearing D Assembly Damage",
    "component": "Bearing D",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN8"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at BPFI around 345\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensors AN6 and AN8 shows BPFI peak indicating bearing D defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3503,
        "line_end": 3505,
        "excerpt": "Figure 7.7 shows the wavelet enveloping spectrum of data measured by sensor AN6 (adjacent to bearing D) ... bearing D fBPFI identified."
      }
    ]
  },
  {
    "id": "planetary_divisible_by_three_fault_pattern",
    "failure_mode": "Gear tooth scuffing",
    "component": "planetary_stage",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "spectral",
        "sideband"
      ],
      "conditions": [
        "tooth_number_divisible_by_three"
      ]
    },
    "note": "Fault pattern repeats every third tooth on all three planets because all planetary component tooth counts are divisible by three."
  },
  {
    "id": "envelope_bearing_peak_rule",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "bearing_ball_fault",
      "bearing_cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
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
        "envelope"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Detects bearing faults when envelope spectrum shows peaks at RPFO, BPFI, BSF, or FTF."
  },
  {
    "id": "low_speed_displacement_concern",
    "failure_mode": "excessive_bearing_housing_displacement",
    "component": "bearing_housing",
    "source_ids": [
      "ISO-20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "velocity_transducer",
        "displacement_calculation"
      ],
      "conditions": [
        "low_rotational_speed",
        "constant_rms_velocity"
      ]
    },
    "note": "Rule captures the situation described where a constant RMS velocity yields increasing displacement as speed drops, potentially endangering ancillary equipment."
  },
  {
    "id": "ims_weak_signature_an6",
    "failure_mode": "IMS gear mesh damage",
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
        "RMS"
      ],
      "conditions": [
        "weak single-file vibration signature"
      ]
    },
    "note": "Round-robin studies reported weak signatures on AN6 for intermediate-speed gear mesh damage."
  },
  {
    "id": "hs_scuffing_harmonics_an7",
    "failure_mode": "High-speed stage scuffing",
    "component": "high_speed_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN9"
      ],
      "analyses": [
        "Spectral",
        "Envelope"
      ],
      "conditions": [
        "elevated gear mesh harmonics near 660\u202fHz",
        "sideband energy ratio growth"
      ]
    },
    "note": "High\u2011speed scuffing is associated with elevated mesh harmonics near 660\u202fHz on AN7 and envelope peaks on AN9 for bearing defects."
  },
  {
    "id": "tacho_ratio_gearbox_input_speed",
    "failure_mode": "gear_ratio_mismatch",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "tacho"
      ],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho measured on output shaft"
      ]
    },
    "note": "Use tacho ratio of input teeth/output teeth (63/26) to convert output RPM to input RPM."
  }
]
```

## File: `gear_failures.json`

_The source document provides explicit tables of damage components and failure modes (L3519‑L3525), sideband energy ratios confirming gear defects (L3428‑L3431), wavelet envelope analyses identifying bearing H and D defects via sensors AN3, AN6 and AN8 (L3475‑L3479, L3503‑L3505), and definitions of gear mesh frequencies fHS_Mesh and fINT_Mesh (L3271‑L3288). These facts are incorporated into the updated failure modes, bearing catalog, damage history, sensor locations, hypothesis rules, and frequency references._

### merge `failure_modes` (+ ['FM_HS_Gear_Scuffing', 'FM_INT_Gear_FrettingCorrosion', 'FM_Annulus_Gear_ScuffingPolishing', 'FM_Sun_Pinion_FrettingCorrosion', 'FM_Bearing_H_FrettingCorrosion', 'FM_Bearing_D_AssemblyDamage', 'FM_Bearing_C_SpacerDamage', 'FM_Bearing_A1_Overheating'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `sensor_locations.json`

_The source document provides explicit tables of damage components and failure modes (L3519‑L3525), sideband energy ratios confirming gear defects (L3428‑L3431), wavelet envelope analyses identifying bearing H and D defects via sensors AN3, AN6 and AN8 (L3475‑L3479, L3503‑L3505), and definitions of gear mesh frequencies fHS_Mesh and fINT_Mesh (L3271‑L3288). These facts are incorporated into the updated failure modes, bearing catalog, damage history, sensor locations, hypothesis rules, and frequency references._

### merge `sensors` (+ ['AN3', 'AN6', 'AN7', 'AN8'])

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
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "Low\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "Intermediate\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "High\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "High\u2011Speed Shaft upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "High\u2011Speed Shaft downwind bearing",
    "direction": "radial"
  },
  "AN10": {
    "location": "Carrier downwind bearing",
    "monitoring_region": "Planet carrier downwind bearing",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ ['high_speed_stage', 'bearing_H_stage', 'bearing_D_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": [
    "AN3",
    "AN4",
    "AN5",
    "AN10"
  ],
  "stage_ims": [
    "AN6"
  ],
  "stage_hss": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "low_speed_stage": [
    "AN5"
  ],
  "bearing_H_stage": [
    "AN3"
  ],
  "bearing_D_stage": [
    "AN6"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `bearing_catalog.json`

_The source document provides explicit tables of damage components and failure modes (L3519‑L3525), sideband energy ratios confirming gear defects (L3428‑L3431), wavelet envelope analyses identifying bearing H and D defects via sensors AN3, AN6 and AN8 (L3475‑L3479, L3503‑L3505), and definitions of gear mesh frequencies fHS_Mesh and fINT_Mesh (L3271‑L3288). These facts are incorporated into the updated failure modes, bearing catalog, damage history, sensor locations, hypothesis rules, and frequency references._

### merge `Bearing_H` (+ ['type', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "FAG 3222",
  "monitored_by_sensors": [
    "AN3"
  ]
}
```

### merge `Bearing_D` (+ ['type', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "NU 2220 ECM",
  "monitored_by_sensors": [
    "AN6",
    "AN8"
  ]
}
```

### merge `Bearing_C1C2` (+ ['type', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "Not identified",
  "monitored_by_sensors": []
}
```

### merge `Bearing_A1` (+ ['type', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "Overheating",
  "monitored_by_sensors": []
}
```

## File: `gearbox_damage_history.json`

_The source document provides explicit tables of damage components and failure modes (L3519‑L3525), sideband energy ratios confirming gear defects (L3428‑L3431), wavelet envelope analyses identifying bearing H and D defects via sensors AN3, AN6 and AN8 (L3475‑L3479, L3503‑L3505), and definitions of gear mesh frequencies fHS_Mesh and fINT_Mesh (L3271‑L3288). These facts are incorporated into the updated failure modes, bearing catalog, damage history, sensor locations, hypothesis rules, and frequency references._

### merge `damage_assessment` (+ ['damage_1', 'damage_2', 'damage_3', 'damage_4', 'damage_5', 'damage_6', 'damage_7', 'damage_8'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "damage_1": {
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 31.4\u202f% (healthy) vs 223.5\u202f% (faulty)."
  },
  "damage_2": {
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 107.7\u202f%."
  },
  "damage_3": {
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "severity": "Moderate",
    "rationale": "Sideband energy ratio increased to 43.7\u202f%."
  },
  "damage_4": {
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 237.5\u202f%."
  },
  "damage_5": {
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "severity": "Severe",
    "rationale": "Wavelet envelope peak at BPFI on sensor AN3."
  },
  "damage_6": {
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "severity": "Moderate",
    "rationale": "Wavelet envelope peak at BPFI on sensor AN6."
  },
  "damage_7": {
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "severity": "Severe",
    "rationale": "Not identified by vibration analysis."
  },
  "damage_8": {
    "component": "Bearing A1",
    "failure_modes": [
      "Overheating"
    ],
    "severity": "Severe",
    "rationale": "Not identified by vibration analysis."
  }
}
```

## File: `frequency_reference.json`

_The source document provides explicit tables of damage components and failure modes (L3519‑L3525), sideband energy ratios confirming gear defects (L3428‑L3431), wavelet envelope analyses identifying bearing H and D defects via sensors AN3, AN6 and AN8 (L3475‑L3479, L3503‑L3505), and definitions of gear mesh frequencies fHS_Mesh and fINT_Mesh (L3271‑L3288). These facts are incorporated into the updated failure modes, bearing catalog, damage history, sensor locations, hypothesis rules, and frequency references._

### merge `gear_mesh_frequencies` (+ ['fHS_Mesh', 'fINT_Mesh'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "planet_ring": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    },
    "sun_planet": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    }
  },
  "intermediate_stage": {
    "sun_shaft_intermediate": {
      "hz_1800rpm": 10350.0,
      "hz_1200rpm": 172.5
    }
  },
  "high_speed_stage": {
    "intermediate_hss": {
      "hz_1800rpm": 39600.0,
      "hz_1200rpm": 660.0
    }
  },
  "fHS_Mesh": {
    "description": "High\u2011speed stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3271,
        "line_end": 3284,
        "excerpt": "fHS_Mesh, fHS_Mesh+f2, fHS_Mesh-f2, ... 2*fHS_Mesh"
      }
    ]
  },
  "fINT_Mesh": {
    "description": "Intermediate stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3284,
        "line_end": 3288,
        "excerpt": "fINT_Mesh, fINT_Mesh+f2, fINT_Mesh"
      }
    ]
  },
  "ISS_gear": {
    "GMF": 1200
  },
  "HSS_gear": {
    "GMF": 1800
  },
  "high_speed_stage_GMF": 660
}
```

## File: `sources_bibliography.json`

_The document (L4952‑L4961) provides a sensor‑to‑component mapping for AN5‑AN9, while later sections (L5205‑L5210) list detected damage components, modes and severity. Paragraphs L4858‑L4861 and L4874‑L4879 discuss the planetary gear fault pattern caused by tooth numbers divisible by three, supporting a hypothesis rule for repeated fault every third tooth._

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `hypothesis_rules.json`

_The document (L4952‑L4961) provides a sensor‑to‑component mapping for AN5‑AN9, while later sections (L5205‑L5210) list detected damage components, modes and severity. Paragraphs L4858‑L4861 and L4874‑L4879 discuss the planetary gear fault pattern caused by tooth numbers divisible by three, supporting a hypothesis rule for repeated fault every third tooth._

### append to `hypothesis_rules`

```json
[
  {
    "rule_id": "R1",
    "description": "Elevated SER on AN7 indicates scuffing of the high\u2011speed stage gear."
  },
  {
    "id": "HR_BearingH_WaveletEnvelope",
    "failure_mode": "Bearing H Fretting Corrosion",
    "component": "Bearing H",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at ball pass frequency (BPFI) around 218\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensor AN3 shows a clear BPFI peak indicating bearing H defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3475,
        "line_end": 3479,
        "excerpt": "Using the wavelet enveloping technique ... vibration data of the tested gearbox ... sensor AN3 (close to bearing H) ... bearing H is considered defective."
      }
    ]
  },
  {
    "id": "HR_BearingD_WaveletEnvelope",
    "failure_mode": "Bearing D Assembly Damage",
    "component": "Bearing D",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN8"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at BPFI around 345\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensors AN6 and AN8 shows BPFI peak indicating bearing D defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3503,
        "line_end": 3505,
        "excerpt": "Figure 7.7 shows the wavelet enveloping spectrum of data measured by sensor AN6 (adjacent to bearing D) ... bearing D fBPFI identified."
      }
    ]
  },
  {
    "id": "planetary_divisible_by_three_fault_pattern",
    "failure_mode": "Gear tooth scuffing",
    "component": "planetary_stage",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "spectral",
        "sideband"
      ],
      "conditions": [
        "tooth_number_divisible_by_three"
      ]
    },
    "note": "Fault pattern repeats every third tooth on all three planets because all planetary component tooth counts are divisible by three."
  },
  {
    "id": "envelope_bearing_peak_rule",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "bearing_ball_fault",
      "bearing_cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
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
        "envelope"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Detects bearing faults when envelope spectrum shows peaks at RPFO, BPFI, BSF, or FTF."
  },
  {
    "id": "low_speed_displacement_concern",
    "failure_mode": "excessive_bearing_housing_displacement",
    "component": "bearing_housing",
    "source_ids": [
      "ISO-20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "velocity_transducer",
        "displacement_calculation"
      ],
      "conditions": [
        "low_rotational_speed",
        "constant_rms_velocity"
      ]
    },
    "note": "Rule captures the situation described where a constant RMS velocity yields increasing displacement as speed drops, potentially endangering ancillary equipment."
  },
  {
    "id": "ims_weak_signature_an6",
    "failure_mode": "IMS gear mesh damage",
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
        "RMS"
      ],
      "conditions": [
        "weak single-file vibration signature"
      ]
    },
    "note": "Round-robin studies reported weak signatures on AN6 for intermediate-speed gear mesh damage."
  },
  {
    "id": "hs_scuffing_harmonics_an7",
    "failure_mode": "High-speed stage scuffing",
    "component": "high_speed_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN9"
      ],
      "analyses": [
        "Spectral",
        "Envelope"
      ],
      "conditions": [
        "elevated gear mesh harmonics near 660\u202fHz",
        "sideband energy ratio growth"
      ]
    },
    "note": "High\u2011speed scuffing is associated with elevated mesh harmonics near 660\u202fHz on AN7 and envelope peaks on AN9 for bearing defects."
  },
  {
    "id": "tacho_ratio_gearbox_input_speed",
    "failure_mode": "gear_ratio_mismatch",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "tacho"
      ],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho measured on output shaft"
      ]
    },
    "note": "Use tacho ratio of input teeth/output teeth (63/26) to convert output RPM to input RPM."
  }
]
```

## File: `hypothesis_rules.json`

_The document (L4952‑L4961) provides a sensor‑to‑component mapping for AN5‑AN9, while later sections (L5205‑L5210) list detected damage components, modes and severity. Paragraphs L4858‑L4861 and L4874‑L4879 discuss the planetary gear fault pattern caused by tooth numbers divisible by three, supporting a hypothesis rule for repeated fault every third tooth._

### merge `disambiguation_matrix` (+ ['planetary_vs_sun_annulus_fault'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_vs_sun_annulus_fault": {
    "favor_a": [
      "fault pattern repeats every third tooth on all three planets",
      "identical sideband signatures on AN6\u2011AN9"
    ],
    "favor_b": [
      "inspection report shows fault localized on sun or annulus gear",
      "far\u2011from\u2011hunting design can cause false planet indication"
    ]
  }
}
```

## File: `gear_failures.json`

_The document (L4952‑L4961) provides a sensor‑to‑component mapping for AN5‑AN9, while later sections (L5205‑L5210) list detected damage components, modes and severity. Paragraphs L4858‑L4861 and L4874‑L4879 discuss the planetary gear fault pattern caused by tooth numbers divisible by three, supporting a hypothesis rule for repeated fault every third tooth._

### merge `failure_modes` (+ ['fm_gear_tooth_scuffing', 'fm_gear_tooth_crack', 'fm_bearing_outer_race_fault', 'fm_bearing_inner_race_fault', 'fm_gear_misalignment'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `knowledge_graph.json`

_The document (L4952‑L4961) provides a sensor‑to‑component mapping for AN5‑AN9, while later sections (L5205‑L5210) list detected damage components, modes and severity. Paragraphs L4858‑L4861 and L4874‑L4879 discuss the planetary gear fault pattern caused by tooth numbers divisible by three, supporting a hypothesis rule for repeated fault every third tooth._

### append to `nodes`

```json
[
  {
    "id": "sensor_AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3"
  },
  {
    "id": "sensor_AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4"
  },
  {
    "id": "sensor_AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5"
  },
  {
    "id": "sensor_AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6"
  },
  {
    "id": "sensor_AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7"
  },
  {
    "id": "sensor_AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8"
  },
  {
    "id": "sensor_AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9"
  },
  {
    "id": "sensor_AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10"
  },
  {
    "id": "comp_ring_gear",
    "type": "component",
    "label": "Ring gear",
    "component_id": "ring_gear"
  },
  {
    "id": "comp_planet_gear",
    "type": "component",
    "label": "Planet gear",
    "component_id": "planet_gear"
  },
  {
    "id": "comp_sun_pinion",
    "type": "component",
    "label": "Sun pinion",
    "component_id": "sun_pinion"
  },
  {
    "id": "comp_intermediate_gear",
    "type": "component",
    "label": "Intermediate gear",
    "component_id": "intermediate_gear"
  },
  {
    "id": "comp_intermediate_pinion",
    "type": "component",
    "label": "Intermediate pinion",
    "component_id": "intermediate_pinion"
  },
  {
    "id": "comp_hss_gear",
    "type": "component",
    "label": "High speed stage gear",
    "component_id": "hss_gear"
  },
  {
    "id": "comp_hss_pinion",
    "type": "component",
    "label": "High speed stage pinion",
    "component_id": "hss_pinion"
  },
  {
    "id": "comp_planet_carrier",
    "type": "component",
    "label": "Planet carrier (PLC)",
    "component_id": "planet_carrier"
  },
  {
    "id": "bearing_HSS_upwind",
    "type": "component",
    "label": "HSS upwind bearing",
    "component_id": "bearing_hss_upwind"
  },
  {
    "id": "bearing_HSS_downwind",
    "type": "component",
    "label": "HSS downwind bearing",
    "component_id": "bearing_hss_downwind"
  },
  {
    "id": "bearing_ISS_upwind",
    "type": "component",
    "label": "ISS upwind bearing",
    "component_id": "bearing_iss_upwind"
  },
  {
    "id": "bearing_ISS_downwind",
    "type": "component",
    "label": "ISS downwind bearing",
    "component_id": "bearing_iss_downwind"
  },
  {
    "id": "bearing_planet_carrier_downwind",
    "type": "component",
    "label": "Planet carrier downwind bearing",
    "component_id": "bearing_planet_carrier_downwind"
  },
  {
    "id": "stage_low_speed_planetary",
    "type": "component",
    "label": "Low speed planetary stage",
    "component_id": "stage_ls"
  },
  {
    "id": "stage_intermediate",
    "type": "component",
    "label": "Intermediate speed stage",
    "component_id": "stage_ims"
  },
  {
    "id": "stage_high_speed",
    "type": "component",
    "label": "High speed stage",
    "component_id": "stage_hss"
  },
  {
    "id": "fm_scuffing",
    "type": "failure_mode",
    "label": "Scuffing",
    "failure_mode_id": "scuffing"
  },
  {
    "id": "fm_overheating",
    "type": "failure_mode",
    "label": "Overheating",
    "failure_mode_id": "overheating"
  },
  {
    "id": "fm_fretting_corrosion",
    "type": "failure_mode",
    "label": "Fretting corrosion",
    "failure_mode_id": "fretting_corrosion"
  },
  {
    "id": "fm_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing wear",
    "failure_mode_id": "polishing_wear"
  },
  {
    "id": "fm_assembly_damage",
    "type": "failure_mode",
    "label": "Assembly damage",
    "failure_mode_id": "assembly_damage"
  },
  {
    "id": "fm_plastic_deformation",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "plastic_deformation"
  },
  {
    "id": "fm_false_brinnelling",
    "type": "failure_mode",
    "label": "False brinelling",
    "failure_mode_id": "false_brinnelling"
  },
  {
    "id": "fm_debris_dents",
    "type": "failure_mode",
    "label": "Debris dents",
    "failure_mode_id": "debris_dents"
  },
  {
    "id": "fm_contact_corrosion",
    "type": "failure_mode",
    "label": "Contact corrosion",
    "failure_mode_id": "contact_corrosion"
  },
  {
    "id": "fm_abrasion",
    "type": "failure_mode",
    "label": "Abrasion",
    "failure_mode_id": "abrasion"
  },
  {
    "id": "fm_misalignment",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "misalignment"
  },
  {
    "id": "fm_adhesive_wear",
    "type": "failure_mode",
    "label": "Adhesive wear",
    "failure_mode_id": "adhesive_wear"
  },
  {
    "id": "metric_SER",
    "type": "metric",
    "label": "Sideband Energy Ratio (SER)",
    "metric_key": "SER"
  },
  {
    "id": "metric_envelope_BPFI",
    "type": "metric",
    "label": "Envelope BPFI peak",
    "metric_key": "BPFI"
  },
  {
    "id": "metric_envelope_BPFO",
    "type": "metric",
    "label": "Envelope BPFO peak",
    "metric_key": "BPFO"
  },
  {
    "id": "metric_RMS",
    "type": "metric",
    "label": "Root Mean Square (RMS)",
    "metric_key": "RMS"
  },
  {
    "id": "metric_CrestFactor",
    "type": "metric",
    "label": "Crest Factor",
    "metric_key": "CF"
  },
  {
    "id": "metric_SpectralKurtosis",
    "type": "metric",
    "label": "Spectral Kurtosis",
    "metric_key": "SK"
  },
  {
    "id": "src_1048981",
    "type": "source",
    "label": "NREL Round Robin Report",
    "source_id": "1048981.pdf"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9"
  },
  {
    "id": "ISS_gear",
    "type": "component",
    "label": "ISS Gear"
  },
  {
    "id": "ISS_pinion",
    "type": "component",
    "label": "ISS Pinion"
  },
  {
    "id": "HSS_pinion",
    "type": "component",
    "label": "HSS Pinion"
  },
  {
    "id": "HSS_downwind_bearing",
    "type": "component",
    "label": "HSS Downwind Bearing"
  },
  {
    "id": "ISS_upwind_bearing",
    "type": "component",
    "label": "ISS Upwind Bearing"
  },
  {
    "id": "ISS_downwind_bearing",
    "type": "component",
    "label": "ISS Downwind Bearing"
  },
  {
    "id": "HSS_upwind_bearing",
    "type": "component",
    "label": "HSS Upwind Bearing"
  },
  {
    "id": "source_1048981",
    "type": "source",
    "label": "1048981.pdf"
  },
  {
    "id": "HS_gear_scuffing",
    "type": "failure_mode",
    "label": "High\u2011speed gearset scuffing"
  },
  {
    "id": "sun_spline_fretting_corrosion",
    "type": "failure_mode",
    "label": "Sun spline fretting corrosion"
  },
  {
    "id": "bearing_A1",
    "type": "component",
    "label": "Bearing A1 (TRB)"
  },
  {
    "id": "bearing_E1_E2",
    "type": "component",
    "label": "TRB bearings E1/E2"
  },
  {
    "id": "high_speed_stage",
    "type": "stage",
    "label": "High\u2011speed stage (HS)"
  },
  {
    "id": "intermediate_stage",
    "type": "stage",
    "label": "Intermediate stage (INT)"
  },
  {
    "id": "low_speed_stage",
    "type": "stage",
    "label": "Low\u2011speed stage (LS)"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "sensor_AN3",
    "to": "comp_ring_gear",
    "relation": "monitors"
  },
  {
    "id": "e2",
    "from": "sensor_AN4",
    "to": "comp_ring_gear",
    "relation": "monitors"
  },
  {
    "id": "e3",
    "from": "sensor_AN5",
    "to": "stage_low_speed_planetary",
    "relation": "monitors"
  },
  {
    "id": "e4",
    "from": "sensor_AN6",
    "to": "stage_intermediate",
    "relation": "monitors"
  },
  {
    "id": "e5",
    "from": "sensor_AN7",
    "to": "stage_high_speed",
    "relation": "monitors"
  },
  {
    "id": "e6",
    "from": "sensor_AN8",
    "to": "bearing_HSS_upwind",
    "relation": "monitors"
  },
  {
    "id": "e7",
    "from": "sensor_AN9",
    "to": "bearing_HSS_downwind",
    "relation": "monitors"
  },
  {
    "id": "e8",
    "from": "sensor_AN10",
    "to": "bearing_planet_carrier_downwind",
    "relation": "monitors"
  },
  {
    "id": "e9",
    "from": "sensor_AN7",
    "to": "metric_SER",
    "relation": "measures"
  },
  {
    "id": "e10",
    "from": "sensor_AN10",
    "to": "metric_envelope_BPFI",
    "relation": "measures"
  },
  {
    "id": "e11",
    "from": "metric_SER",
    "to": "fm_scuffing",
    "relation": "indicates"
  },
  {
    "id": "e12",
    "from": "metric_envelope_BPFI",
    "to": "fm_fretting_corrosion",
    "relation": "indicates"
  },
  {
    "id": "e13",
    "from": "comp_hss_gear",
    "to": "fm_scuffing",
    "relation": "has_failure_mode"
  },
  {
    "id": "e14",
    "from": "bearing_HSS_downwind",
    "to": "fm_overheating",
    "relation": "has_failure_mode"
  },
  {
    "id": "e15",
    "from": "bearing_ISS_upwind",
    "to": "fm_fretting_corrosion",
    "relation": "has_failure_mode"
  },
  {
    "id": "e16",
    "from": "bearing_ISS_downwind",
    "to": "fm_fretting_corrosion",
    "relation": "has_failure_mode"
  },
  {
    "id": "e17",
    "from": "bearing_planet_carrier_downwind",
    "to": "fm_fretting_corrosion",
    "relation": "has_failure_mode"
  },
  {
    "id": "e18",
    "from": "sensor_AN3",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e19",
    "from": "sensor_AN4",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e20",
    "from": "sensor_AN5",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e21",
    "from": "sensor_AN6",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e22",
    "from": "sensor_AN7",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e23",
    "from": "sensor_AN8",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e24",
    "from": "sensor_AN9",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e25",
    "from": "sensor_AN10",
    "to": "src_1048981",
    "relation": "supports"
  }
]
```

## File: `component_registry.json`

_The document (L4952‑L4961) provides a sensor‑to‑component mapping for AN5‑AN9, while later sections (L5205‑L5210) list detected damage components, modes and severity. Paragraphs L4858‑L4861 and L4874‑L4879 discuss the planetary gear fault pattern caused by tooth numbers divisible by three, supporting a hypothesis rule for repeated fault every third tooth._

### merge `stages` (+ ['low_speed_stage', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": {
    "name": "Low speed planetary stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "stage_ims": {
    "name": "Intermediate speed stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "stage_hss": {
    "name": "High speed stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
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
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "low_speed_stage": {
    "name": "Low\u2011speed stage (LS)",
    "sensors_primary": []
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
    ]
  }
}
```

### merge `sensor_registry` (+ ['AN5', 'AN6', 'AN7', 'AN8', 'AN9'])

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
    "component": "HS\u2011SH upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "HS\u2011SH downwind bearing"
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Carrier downwind bearing"
  }
}
```

### merge `damage_locations` (+ ['damage_1', 'damage_2', 'damage_3', 'damage_4', 'damage_5'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "damage_1": {
    "component_id": "HSS_pinion",
    "verified_failures": [
      "Gear tooth failure"
    ]
  },
  "damage_2": {
    "component_id": "HSS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_3": {
    "component_id": "ISS_gear",
    "verified_failures": [
      "Early gear failure"
    ]
  },
  "damage_4": {
    "component_id": "ISS_upwind_bearing",
    "verified_failures": [
      "Inner race fault"
    ]
  },
  "damage_5": {
    "component_id": "ISS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_6": {
    "component_id": "intermediate_shaft_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_7": {
    "component_id": "high_speed_shaft_downwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_8": {
    "component_id": "planet_carrier_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_OUTER_RACE"
    ]
  }
}
```

## File: `sensor_locations.json`

_The document (L4952‑L4961) provides a sensor‑to‑component mapping for AN5‑AN9, while later sections (L5205‑L5210) list detected damage components, modes and severity. Paragraphs L4858‑L4861 and L4874‑L4879 discuss the planetary gear fault pattern caused by tooth numbers divisible by three, supporting a hypothesis rule for repeated fault every third tooth._

### merge `sensors` (+ ['AN5', 'AN6', 'AN7', 'AN8', 'AN9'])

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
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "Low\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "Intermediate\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "High\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "High\u2011Speed Shaft upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "High\u2011Speed Shaft downwind bearing",
    "direction": "radial"
  },
  "AN10": {
    "location": "Carrier downwind bearing",
    "monitoring_region": "Planet carrier downwind bearing",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ ['low_speed_stage', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": [
    "AN3",
    "AN4",
    "AN5",
    "AN10"
  ],
  "stage_ims": [
    "AN6"
  ],
  "stage_hss": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "low_speed_stage": [
    "AN5"
  ],
  "bearing_H_stage": [
    "AN3"
  ],
  "bearing_D_stage": [
    "AN6"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `frequency_reference.json`

_The document (L4952‑L4961) provides a sensor‑to‑component mapping for AN5‑AN9, while later sections (L5205‑L5210) list detected damage components, modes and severity. Paragraphs L4858‑L4861 and L4874‑L4879 discuss the planetary gear fault pattern caused by tooth numbers divisible by three, supporting a hypothesis rule for repeated fault every third tooth._

### merge `bearing_defect_frequencies` (+ ['ISS_upwind_bearing', 'ISS_downwind_bearing', 'HSS_upwind_bearing', 'HSS_downwind_bearing'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HSS_A1": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45,
    "roller_defect_hz_1800rpm": 10.44,
    "outer_race_hz_1800rpm": 12.7,
    "inner_race_hz_1800rpm": 15.3
  },
  "HSS_A2": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "HSS_B": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "intermediate_shaft_upwind_BPFI": {
    "frequency_hz": 73,
    "description": "Ball Pass Frequency Inner race for intermediate shaft upwind bearing"
  },
  "high_speed_shaft_downwind_BPFI": {
    "frequency_hz": 345,
    "description": "Ball Pass Frequency Inner race for high speed shaft downwind bearing"
  },
  "planet_carrier_upwind_BPFO": {
    "frequency_hz": null,
    "description": "Ball Pass Frequency Outer race for planet carrier upwind bearing (frequency not explicitly given)"
  },
  "ISS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "ISS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  }
}
```

### merge `gear_mesh_frequencies` (+ ['ISS_gear', 'HSS_gear'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "planet_ring": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    },
    "sun_planet": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    }
  },
  "intermediate_stage": {
    "sun_shaft_intermediate": {
      "hz_1800rpm": 10350.0,
      "hz_1200rpm": 172.5
    }
  },
  "high_speed_stage": {
    "intermediate_hss": {
      "hz_1800rpm": 39600.0,
      "hz_1200rpm": 660.0
    }
  },
  "fHS_Mesh": {
    "description": "High\u2011speed stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3271,
        "line_end": 3284,
        "excerpt": "fHS_Mesh, fHS_Mesh+f2, fHS_Mesh-f2, ... 2*fHS_Mesh"
      }
    ]
  },
  "fINT_Mesh": {
    "description": "Intermediate stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3284,
        "line_end": 3288,
        "excerpt": "fINT_Mesh, fINT_Mesh+f2, fINT_Mesh"
      }
    ]
  },
  "ISS_gear": {
    "GMF": 1200
  },
  "HSS_gear": {
    "GMF": 1800
  },
  "high_speed_stage_GMF": 660
}
```

## File: `analysis_tool_catalog.json`

_The document (L4952‑L4961) provides a sensor‑to‑component mapping for AN5‑AN9, while later sections (L5205‑L5210) list detected damage components, modes and severity. Paragraphs L4858‑L4861 and L4874‑L4879 discuss the planetary gear fault pattern caused by tooth numbers divisible by three, supporting a hypothesis rule for repeated fault every third tooth._

### merge `tools` (+ ['sideband_kurtosis', 'envelope_detection'])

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
  },
  "sideband_kurtosis": {
    "id": "sideband_kurtosis",
    "name": "Sideband & Kurtosis Analyzer",
    "domain": "frequency_domain"
  },
  "envelope_detection": {
    "id": "envelope_detection",
    "name": "Envelope Detector",
    "domain": "time_domain"
  },
  "envelope": {
    "id": "envelope",
    "name": "Envelope Analysis",
    "domain": "frequency_domain"
  }
}
```

### append to `screening_sequence`

```json
[
  "rms",
  "envelope_detection",
  "sideband_kurtosis",
  "rms",
  "envelope"
]
```

## File: `sources_bibliography.json`

_The report provides nameplate data (gear ratio 1:81.491, power rating 800 kW, speeds 22.21/1810 rpm) and detailed failure observations such as HS gear scuffing (L254‑L257), sun spline fretting corrosion (L258‑L260), O‑ring seal scuffing (L476‑L480), bearing A1 overheating (L535‑L539), and excessive endplay in bearings E1/E2 (L931‑L938). Bearing catalog numbers are listed in Table 5 (L236‑L246). Recommendations for remediation are given in the Recommendations section (L341‑L393). These facts are used to create bibliography, component registry, bearing catalog, failure mode entries, and a minimal knowledge graph._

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `gear_failures.json`

_The report provides nameplate data (gear ratio 1:81.491, power rating 800 kW, speeds 22.21/1810 rpm) and detailed failure observations such as HS gear scuffing (L254‑L257), sun spline fretting corrosion (L258‑L260), O‑ring seal scuffing (L476‑L480), bearing A1 overheating (L535‑L539), and excessive endplay in bearings E1/E2 (L931‑L938). Bearing catalog numbers are listed in Table 5 (L236‑L246). Recommendations for remediation are given in the Recommendations section (L341‑L393). These facts are used to create bibliography, component registry, bearing catalog, failure mode entries, and a minimal knowledge graph._

### merge `failure_modes` (+ ['HS_gear_scuffing', 'sun_spline_fretting_corrosion', 'O_ring_seal_scuffing', 'bearing_A1_overheating', 'bearing_E1_E2_excessive_endplay'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `knowledge_graph.json`

_The report provides nameplate data (gear ratio 1:81.491, power rating 800 kW, speeds 22.21/1810 rpm) and detailed failure observations such as HS gear scuffing (L254‑L257), sun spline fretting corrosion (L258‑L260), O‑ring seal scuffing (L476‑L480), bearing A1 overheating (L535‑L539), and excessive endplay in bearings E1/E2 (L931‑L938). Bearing catalog numbers are listed in Table 5 (L236‑L246). Recommendations for remediation are given in the Recommendations section (L341‑L393). These facts are used to create bibliography, component registry, bearing catalog, failure mode entries, and a minimal knowledge graph._

### append to `nodes`

```json
[
  {
    "id": "sensor_AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3"
  },
  {
    "id": "sensor_AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4"
  },
  {
    "id": "sensor_AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5"
  },
  {
    "id": "sensor_AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6"
  },
  {
    "id": "sensor_AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7"
  },
  {
    "id": "sensor_AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8"
  },
  {
    "id": "sensor_AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9"
  },
  {
    "id": "sensor_AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10"
  },
  {
    "id": "comp_ring_gear",
    "type": "component",
    "label": "Ring gear",
    "component_id": "ring_gear"
  },
  {
    "id": "comp_planet_gear",
    "type": "component",
    "label": "Planet gear",
    "component_id": "planet_gear"
  },
  {
    "id": "comp_sun_pinion",
    "type": "component",
    "label": "Sun pinion",
    "component_id": "sun_pinion"
  },
  {
    "id": "comp_intermediate_gear",
    "type": "component",
    "label": "Intermediate gear",
    "component_id": "intermediate_gear"
  },
  {
    "id": "comp_intermediate_pinion",
    "type": "component",
    "label": "Intermediate pinion",
    "component_id": "intermediate_pinion"
  },
  {
    "id": "comp_hss_gear",
    "type": "component",
    "label": "High speed stage gear",
    "component_id": "hss_gear"
  },
  {
    "id": "comp_hss_pinion",
    "type": "component",
    "label": "High speed stage pinion",
    "component_id": "hss_pinion"
  },
  {
    "id": "comp_planet_carrier",
    "type": "component",
    "label": "Planet carrier (PLC)",
    "component_id": "planet_carrier"
  },
  {
    "id": "bearing_HSS_upwind",
    "type": "component",
    "label": "HSS upwind bearing",
    "component_id": "bearing_hss_upwind"
  },
  {
    "id": "bearing_HSS_downwind",
    "type": "component",
    "label": "HSS downwind bearing",
    "component_id": "bearing_hss_downwind"
  },
  {
    "id": "bearing_ISS_upwind",
    "type": "component",
    "label": "ISS upwind bearing",
    "component_id": "bearing_iss_upwind"
  },
  {
    "id": "bearing_ISS_downwind",
    "type": "component",
    "label": "ISS downwind bearing",
    "component_id": "bearing_iss_downwind"
  },
  {
    "id": "bearing_planet_carrier_downwind",
    "type": "component",
    "label": "Planet carrier downwind bearing",
    "component_id": "bearing_planet_carrier_downwind"
  },
  {
    "id": "stage_low_speed_planetary",
    "type": "component",
    "label": "Low speed planetary stage",
    "component_id": "stage_ls"
  },
  {
    "id": "stage_intermediate",
    "type": "component",
    "label": "Intermediate speed stage",
    "component_id": "stage_ims"
  },
  {
    "id": "stage_high_speed",
    "type": "component",
    "label": "High speed stage",
    "component_id": "stage_hss"
  },
  {
    "id": "fm_scuffing",
    "type": "failure_mode",
    "label": "Scuffing",
    "failure_mode_id": "scuffing"
  },
  {
    "id": "fm_overheating",
    "type": "failure_mode",
    "label": "Overheating",
    "failure_mode_id": "overheating"
  },
  {
    "id": "fm_fretting_corrosion",
    "type": "failure_mode",
    "label": "Fretting corrosion",
    "failure_mode_id": "fretting_corrosion"
  },
  {
    "id": "fm_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing wear",
    "failure_mode_id": "polishing_wear"
  },
  {
    "id": "fm_assembly_damage",
    "type": "failure_mode",
    "label": "Assembly damage",
    "failure_mode_id": "assembly_damage"
  },
  {
    "id": "fm_plastic_deformation",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "plastic_deformation"
  },
  {
    "id": "fm_false_brinnelling",
    "type": "failure_mode",
    "label": "False brinelling",
    "failure_mode_id": "false_brinnelling"
  },
  {
    "id": "fm_debris_dents",
    "type": "failure_mode",
    "label": "Debris dents",
    "failure_mode_id": "debris_dents"
  },
  {
    "id": "fm_contact_corrosion",
    "type": "failure_mode",
    "label": "Contact corrosion",
    "failure_mode_id": "contact_corrosion"
  },
  {
    "id": "fm_abrasion",
    "type": "failure_mode",
    "label": "Abrasion",
    "failure_mode_id": "abrasion"
  },
  {
    "id": "fm_misalignment",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "misalignment"
  },
  {
    "id": "fm_adhesive_wear",
    "type": "failure_mode",
    "label": "Adhesive wear",
    "failure_mode_id": "adhesive_wear"
  },
  {
    "id": "metric_SER",
    "type": "metric",
    "label": "Sideband Energy Ratio (SER)",
    "metric_key": "SER"
  },
  {
    "id": "metric_envelope_BPFI",
    "type": "metric",
    "label": "Envelope BPFI peak",
    "metric_key": "BPFI"
  },
  {
    "id": "metric_envelope_BPFO",
    "type": "metric",
    "label": "Envelope BPFO peak",
    "metric_key": "BPFO"
  },
  {
    "id": "metric_RMS",
    "type": "metric",
    "label": "Root Mean Square (RMS)",
    "metric_key": "RMS"
  },
  {
    "id": "metric_CrestFactor",
    "type": "metric",
    "label": "Crest Factor",
    "metric_key": "CF"
  },
  {
    "id": "metric_SpectralKurtosis",
    "type": "metric",
    "label": "Spectral Kurtosis",
    "metric_key": "SK"
  },
  {
    "id": "src_1048981",
    "type": "source",
    "label": "NREL Round Robin Report",
    "source_id": "1048981.pdf"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9"
  },
  {
    "id": "ISS_gear",
    "type": "component",
    "label": "ISS Gear"
  },
  {
    "id": "ISS_pinion",
    "type": "component",
    "label": "ISS Pinion"
  },
  {
    "id": "HSS_pinion",
    "type": "component",
    "label": "HSS Pinion"
  },
  {
    "id": "HSS_downwind_bearing",
    "type": "component",
    "label": "HSS Downwind Bearing"
  },
  {
    "id": "ISS_upwind_bearing",
    "type": "component",
    "label": "ISS Upwind Bearing"
  },
  {
    "id": "ISS_downwind_bearing",
    "type": "component",
    "label": "ISS Downwind Bearing"
  },
  {
    "id": "HSS_upwind_bearing",
    "type": "component",
    "label": "HSS Upwind Bearing"
  },
  {
    "id": "source_1048981",
    "type": "source",
    "label": "1048981.pdf"
  },
  {
    "id": "HS_gear_scuffing",
    "type": "failure_mode",
    "label": "High\u2011speed gearset scuffing"
  },
  {
    "id": "sun_spline_fretting_corrosion",
    "type": "failure_mode",
    "label": "Sun spline fretting corrosion"
  },
  {
    "id": "bearing_A1",
    "type": "component",
    "label": "Bearing A1 (TRB)"
  },
  {
    "id": "bearing_E1_E2",
    "type": "component",
    "label": "TRB bearings E1/E2"
  },
  {
    "id": "high_speed_stage",
    "type": "stage",
    "label": "High\u2011speed stage (HS)"
  },
  {
    "id": "intermediate_stage",
    "type": "stage",
    "label": "Intermediate stage (INT)"
  },
  {
    "id": "low_speed_stage",
    "type": "stage",
    "label": "Low\u2011speed stage (LS)"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "sensor_AN3",
    "to": "comp_ring_gear",
    "relation": "monitors"
  },
  {
    "id": "e2",
    "from": "sensor_AN4",
    "to": "comp_ring_gear",
    "relation": "monitors"
  },
  {
    "id": "e3",
    "from": "sensor_AN5",
    "to": "stage_low_speed_planetary",
    "relation": "monitors"
  },
  {
    "id": "e4",
    "from": "sensor_AN6",
    "to": "stage_intermediate",
    "relation": "monitors"
  },
  {
    "id": "e5",
    "from": "sensor_AN7",
    "to": "stage_high_speed",
    "relation": "monitors"
  },
  {
    "id": "e6",
    "from": "sensor_AN8",
    "to": "bearing_HSS_upwind",
    "relation": "monitors"
  },
  {
    "id": "e7",
    "from": "sensor_AN9",
    "to": "bearing_HSS_downwind",
    "relation": "monitors"
  },
  {
    "id": "e8",
    "from": "sensor_AN10",
    "to": "bearing_planet_carrier_downwind",
    "relation": "monitors"
  },
  {
    "id": "e9",
    "from": "sensor_AN7",
    "to": "metric_SER",
    "relation": "measures"
  },
  {
    "id": "e10",
    "from": "sensor_AN10",
    "to": "metric_envelope_BPFI",
    "relation": "measures"
  },
  {
    "id": "e11",
    "from": "metric_SER",
    "to": "fm_scuffing",
    "relation": "indicates"
  },
  {
    "id": "e12",
    "from": "metric_envelope_BPFI",
    "to": "fm_fretting_corrosion",
    "relation": "indicates"
  },
  {
    "id": "e13",
    "from": "comp_hss_gear",
    "to": "fm_scuffing",
    "relation": "has_failure_mode"
  },
  {
    "id": "e14",
    "from": "bearing_HSS_downwind",
    "to": "fm_overheating",
    "relation": "has_failure_mode"
  },
  {
    "id": "e15",
    "from": "bearing_ISS_upwind",
    "to": "fm_fretting_corrosion",
    "relation": "has_failure_mode"
  },
  {
    "id": "e16",
    "from": "bearing_ISS_downwind",
    "to": "fm_fretting_corrosion",
    "relation": "has_failure_mode"
  },
  {
    "id": "e17",
    "from": "bearing_planet_carrier_downwind",
    "to": "fm_fretting_corrosion",
    "relation": "has_failure_mode"
  },
  {
    "id": "e18",
    "from": "sensor_AN3",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e19",
    "from": "sensor_AN4",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e20",
    "from": "sensor_AN5",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e21",
    "from": "sensor_AN6",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e22",
    "from": "sensor_AN7",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e23",
    "from": "sensor_AN8",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e24",
    "from": "sensor_AN9",
    "to": "src_1048981",
    "relation": "supports"
  },
  {
    "id": "e25",
    "from": "sensor_AN10",
    "to": "src_1048981",
    "relation": "supports"
  }
]
```

## File: `component_registry.json`

_The report provides nameplate data (gear ratio 1:81.491, power rating 800 kW, speeds 22.21/1810 rpm) and detailed failure observations such as HS gear scuffing (L254‑L257), sun spline fretting corrosion (L258‑L260), O‑ring seal scuffing (L476‑L480), bearing A1 overheating (L535‑L539), and excessive endplay in bearings E1/E2 (L931‑L938). Bearing catalog numbers are listed in Table 5 (L236‑L246). Recommendations for remediation are given in the Recommendations section (L341‑L393). These facts are used to create bibliography, component registry, bearing catalog, failure mode entries, and a minimal knowledge graph._

### merge `stages` (+ ['high_speed_stage', 'intermediate_stage', 'low_speed_stage', 'planetary_stage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": {
    "name": "Low speed planetary stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "stage_ims": {
    "name": "Intermediate speed stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "stage_hss": {
    "name": "High speed stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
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
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "low_speed_stage": {
    "name": "Low\u2011speed stage (LS)",
    "sensors_primary": []
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
    ]
  }
}
```

### merge `sensor_registry` (+ [])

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
    "component": "HS\u2011SH upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "HS\u2011SH downwind bearing"
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Carrier downwind bearing"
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
    "component_id": "HSS_pinion",
    "verified_failures": [
      "Gear tooth failure"
    ]
  },
  "damage_2": {
    "component_id": "HSS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_3": {
    "component_id": "ISS_gear",
    "verified_failures": [
      "Early gear failure"
    ]
  },
  "damage_4": {
    "component_id": "ISS_upwind_bearing",
    "verified_failures": [
      "Inner race fault"
    ]
  },
  "damage_5": {
    "component_id": "ISS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_6": {
    "component_id": "intermediate_shaft_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_7": {
    "component_id": "high_speed_shaft_downwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_8": {
    "component_id": "planet_carrier_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_OUTER_RACE"
    ]
  }
}
```

## File: `bearing_catalog.json`

_The report provides nameplate data (gear ratio 1:81.491, power rating 800 kW, speeds 22.21/1810 rpm) and detailed failure observations such as HS gear scuffing (L254‑L257), sun spline fretting corrosion (L258‑L260), O‑ring seal scuffing (L476‑L480), bearing A1 overheating (L535‑L539), and excessive endplay in bearings E1/E2 (L931‑L938). Bearing catalog numbers are listed in Table 5 (L236‑L246). Recommendations for remediation are given in the Recommendations section (L341‑L393). These facts are used to create bibliography, component registry, bearing catalog, failure mode entries, and a minimal knowledge graph._

### merge `A1` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "TRB",
  "catalog_number": "SKF 32222 J2",
  "monitored_by_sensors": []
}
```

### merge `A2` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "TRB",
  "catalog_number": "SKF 32222 J2",
  "monitored_by_sensors": []
}
```

### merge `B` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "CRB",
  "catalog_number": "FAG NU2220E.M1.C3",
  "monitored_by_sensors": []
}
```

### merge `C1` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "TRB",
  "catalog_number": "SKF 32032X",
  "monitored_by_sensors": []
}
```

### merge `C2` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "TRB",
  "catalog_number": "SKF 32032X",
  "monitored_by_sensors": []
}
```

### merge `D` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "CRB",
  "catalog_number": "FAG NU2220E.M1.C3",
  "monitored_by_sensors": []
}
```

### merge `E1` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "TRB",
  "catalog_number": "SKF 32948*",
  "monitored_by_sensors": []
}
```

### merge `E2` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "TRB",
  "catalog_number": "SKF 32948*",
  "monitored_by_sensors": []
}
```

### merge `F` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "fcCRB",
  "catalog_number": "INA SL 18 1856E",
  "monitored_by_sensors": []
}
```

### merge `G` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "fcCRB",
  "catalog_number": "INA SL 18 1880 72/K10",
  "monitored_by_sensors": []
}
```

### merge `H` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "fcCRB",
  "catalog_number": "INA SL 18 1892E",
  "monitored_by_sensors": []
}
```

### merge `1G` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "CRB",
  "catalog_number": "FAG NJ2232E.M1.C3",
  "monitored_by_sensors": []
}
```

### merge `1R` (+ ['type', 'catalog_number', 'monitored_by_sensors'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "type": "CRB",
  "catalog_number": "FAG NJ2232E.M1.C3",
  "monitored_by_sensors": []
}
```

## File: `sources_bibliography.json`

_The source document (L152‑154, L333‑338) describes how bending moments create gear tooth edge loading and micropitting, while L166‑174 detail axial motion of the main shaft and carrier due to thrust, indicating bearing fatigue risk. These observations support the added failure modes._

### merge `sources` (+ ['NREL_55207_2012'])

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `gear_failures.json`

_The source document (L152‑154, L333‑338) describes how bending moments create gear tooth edge loading and micropitting, while L166‑174 detail axial motion of the main shaft and carrier due to thrust, indicating bearing fatigue risk. These observations support the added failure modes._

### merge `failure_modes` (+ ['FM001', 'FM002'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `gear_failures.json`

_The source document describes spalling as a surface‑initiated fatigue that follows an indentation caused by over‑rolled contaminants (see L318‑L324) and defines false brinelling as marks on raceways due to static vibration (see L731‑L733). These descriptions are incorporated as new failure mode entries._

### merge `failure_modes` (+ ['spalling', 'false_brinnelling'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `gear_failures.json`

_The document provides detailed descriptions of bearing trouble conditions and their solutions (e.g., creep from unbalance L1353‑L1356, loose lock nut L1364‑L1374, excessive clearance L1404‑L1408, false brinelling during standstill L1432‑L1437, surface‑initiated fatigue spalling L1450‑L1454, abrasive wear L2310‑L2315, adhesive wear L2398‑L2405, moisture corrosion L2549‑L2554, electrical erosion L2720‑L2728, overload deformation L2845‑L2850). These were extracted as factual updates to the knowledge base, forming new failure‑mode entries with associated symptoms and recommended actions._

### merge `failure_modes` (+ ['FM_creep', 'FM_loose_lock_nut', 'FM_excessive_internal_clearance', 'FM_false_brinnelling', 'FM_surface_fatigue_spalling', 'FM_abrasive_wear', 'FM_adhesive_wear', 'FM_moisture_corrosion', 'FM_electrical_erosion', 'FM_overload_deformation'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `component_registry.json`

_The provided document segment describes bearing damage mechanisms and failure modes but does not contain any information about specific gearbox components, sensors (AN3‑AN10), frequencies, or damage history relevant to the current knowledge base. Consequently, no updates to existing structures such as bibliography, failure modes, or reasoning rules are required beyond acknowledging the source._

### merge `stages` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": {
    "name": "Low speed planetary stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "stage_ims": {
    "name": "Intermediate speed stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "stage_hss": {
    "name": "High speed stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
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
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "low_speed_stage": {
    "name": "Low\u2011speed stage (LS)",
    "sensors_primary": []
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "sensors_primary": [
      "AN5"
    ]
  }
}
```

### merge `sensor_registry` (+ [])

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
    "component": "HS\u2011SH upwind bearing"
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "HS\u2011SH downwind bearing"
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Carrier downwind bearing"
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
    "component_id": "HSS_pinion",
    "verified_failures": [
      "Gear tooth failure"
    ]
  },
  "damage_2": {
    "component_id": "HSS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_3": {
    "component_id": "ISS_gear",
    "verified_failures": [
      "Early gear failure"
    ]
  },
  "damage_4": {
    "component_id": "ISS_upwind_bearing",
    "verified_failures": [
      "Inner race fault"
    ]
  },
  "damage_5": {
    "component_id": "ISS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_6": {
    "component_id": "intermediate_shaft_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_7": {
    "component_id": "high_speed_shaft_downwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_8": {
    "component_id": "planet_carrier_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_OUTER_RACE"
    ]
  }
}
```

## File: `sensor_locations.json`

_The provided document segment describes bearing damage mechanisms and failure modes but does not contain any information about specific gearbox components, sensors (AN3‑AN10), frequencies, or damage history relevant to the current knowledge base. Consequently, no updates to existing structures such as bibliography, failure modes, or reasoning rules are required beyond acknowledging the source._

### merge `sensors` (+ [])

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
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "Low\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "Intermediate\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "High\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "High\u2011Speed Shaft upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "High\u2011Speed Shaft downwind bearing",
    "direction": "radial"
  },
  "AN10": {
    "location": "Carrier downwind bearing",
    "monitoring_region": "Planet carrier downwind bearing",
    "direction": "radial"
  }
}
```

### merge `sensor_relationships` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": [
    "AN3",
    "AN4",
    "AN5",
    "AN10"
  ],
  "stage_ims": [
    "AN6"
  ],
  "stage_hss": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "low_speed_stage": [
    "AN5"
  ],
  "bearing_H_stage": [
    "AN3"
  ],
  "bearing_D_stage": [
    "AN6"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `gearbox_kinematics.json`

_The provided document segment describes bearing damage mechanisms and failure modes but does not contain any information about specific gearbox components, sensors (AN3‑AN10), frequencies, or damage history relevant to the current knowledge base. Consequently, no updates to existing structures such as bibliography, failure modes, or reasoning rules are required beyond acknowledging the source._

### merge `sensor_to_stage_mapping` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": "stage_ls",
  "AN4": "stage_ls",
  "AN5": "stage_ls",
  "AN6": "stage_ims",
  "AN7": "stage_hss",
  "AN8": "stage_hss",
  "AN9": "stage_hss",
  "AN10": "stage_ls"
}
```

## File: `gearbox_structure.json`

_The provided document segment describes bearing damage mechanisms and failure modes but does not contain any information about specific gearbox components, sensors (AN3‑AN10), frequencies, or damage history relevant to the current knowledge base. Consequently, no updates to existing structures such as bibliography, failure modes, or reasoning rules are required beyond acknowledging the source._

### merge `stages` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": {
    "components": [
      "Ring gear",
      "Low speed shaft",
      "Planet carrier"
    ]
  },
  "stage_ims": {
    "components": [
      "Intermediate gear",
      "Intermediate shaft"
    ]
  },
  "stage_hss": {
    "components": [
      "High speed gear",
      "High speed shaft",
      "HSS bearings"
    ]
  }
}
```

### merge `sensor_to_stage_mapping` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "AN3": "stage_ls",
  "AN4": "stage_ls",
  "AN5": "stage_ls",
  "AN6": "stage_ims",
  "AN7": "stage_hss",
  "AN8": "stage_hss",
  "AN9": "stage_hss",
  "AN10": "stage_ls"
}
```

### merge `reasoning_rules` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "R1": "Elevated SER on AN7 indicates HSS gear scuffing."
}
```

## File: `bearing_catalog.json`

_The provided document segment describes bearing damage mechanisms and failure modes but does not contain any information about specific gearbox components, sensors (AN3‑AN10), frequencies, or damage history relevant to the current knowledge base. Consequently, no updates to existing structures such as bibliography, failure modes, or reasoning rules are required beyond acknowledging the source._

### merge `planet_carrier` (+ [])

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
  },
  "HS_Bearing_1": {
    "type": "roller bearing",
    "monitored_by_sensors": [
      "AN9"
    ]
  }
}
```

## File: `gearbox_damage_history.json`

_The provided document segment describes bearing damage mechanisms and failure modes but does not contain any information about specific gearbox components, sensors (AN3‑AN10), frequencies, or damage history relevant to the current knowledge base. Consequently, no updates to existing structures such as bibliography, failure modes, or reasoning rules are required beyond acknowledging the source._

### merge `damage_assessment` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "damage_1": {
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 31.4\u202f% (healthy) vs 223.5\u202f% (faulty)."
  },
  "damage_2": {
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 107.7\u202f%."
  },
  "damage_3": {
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "severity": "Moderate",
    "rationale": "Sideband energy ratio increased to 43.7\u202f%."
  },
  "damage_4": {
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 237.5\u202f%."
  },
  "damage_5": {
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "severity": "Severe",
    "rationale": "Wavelet envelope peak at BPFI on sensor AN3."
  },
  "damage_6": {
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "severity": "Moderate",
    "rationale": "Wavelet envelope peak at BPFI on sensor AN6."
  },
  "damage_7": {
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "severity": "Severe",
    "rationale": "Not identified by vibration analysis."
  },
  "damage_8": {
    "component": "Bearing A1",
    "failure_modes": [
      "Overheating"
    ],
    "severity": "Severe",
    "rationale": "Not identified by vibration analysis."
  }
}
```

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "comp_hss_gear",
    "failure_modes": [
      "fm_scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "bearing_HSS_downwind",
    "failure_modes": [
      "fm_overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "stage_ims",
    "failure_modes": [
      "fm_fretting_corrosion"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 1,
    "component": "high_speed_shaft_pinion",
    "failure_modes": [
      "FM_GEAR_SCUFFING"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "intermediate_speed_shaft_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "high_speed_shaft_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "ring_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "sun_pinion",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 6,
    "component": "intermediate_shaft_upwind_bearing",
    "failure_modes": [
      "FM_BEARING_INNER_RACE"
    ],
    "damage_location_id": "damage_6"
  },
  {
    "damage_number": 7,
    "component": "high_speed_shaft_downwind_bearing",
    "failure_modes": [
      "FM_BEARING_INNER_RACE"
    ],
    "damage_location_id": "damage_7"
  },
  {
    "damage_number": 8,
    "component": "planet_carrier_upwind_bearing",
    "failure_modes": [
      "FM_BEARING_OUTER_RACE"
    ],
    "damage_location_id": "damage_8"
  },
  {
    "damage_number": 1,
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "IMS\u2011SH downwind bearings",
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

_The provided document segment describes bearing damage mechanisms and failure modes but does not contain any information about specific gearbox components, sensors (AN3‑AN10), frequencies, or damage history relevant to the current knowledge base. Consequently, no updates to existing structures such as bibliography, failure modes, or reasoning rules are required beyond acknowledging the source._

## File: `frequency_reference.json`

_The provided document segment describes bearing damage mechanisms and failure modes but does not contain any information about specific gearbox components, sensors (AN3‑AN10), frequencies, or damage history relevant to the current knowledge base. Consequently, no updates to existing structures such as bibliography, failure modes, or reasoning rules are required beyond acknowledging the source._

### merge `operating_points` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "1500_rpm": {
    "speed_hz": 25
  },
  "1800_rpm": {
    "speed_hz": 30
  },
  "3000_rpm": {
    "speed_hz": 50
  },
  "3600_rpm": {
    "speed_hz": 60
  }
}
```

### merge `shaft_frequencies` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "1500_rpm": 25,
  "1800_rpm": 30,
  "3000_rpm": 50,
  "3600_rpm": 60,
  "measurement_range_hz": [
    2,
    500
  ],
  "note": "Shaft displacement frequency measurement range (2\u202fHz to at least 500\u202fHz) as specified in ISO\u202f20816\u20119:2020, \u00a75.2 L277\u2011L280."
}
```

### merge `gear_mesh_frequencies` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "planet_ring": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    },
    "sun_planet": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    }
  },
  "intermediate_stage": {
    "sun_shaft_intermediate": {
      "hz_1800rpm": 10350.0,
      "hz_1200rpm": 172.5
    }
  },
  "high_speed_stage": {
    "intermediate_hss": {
      "hz_1800rpm": 39600.0,
      "hz_1200rpm": 660.0
    }
  },
  "fHS_Mesh": {
    "description": "High\u2011speed stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3271,
        "line_end": 3284,
        "excerpt": "fHS_Mesh, fHS_Mesh+f2, fHS_Mesh-f2, ... 2*fHS_Mesh"
      }
    ]
  },
  "fINT_Mesh": {
    "description": "Intermediate stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3284,
        "line_end": 3288,
        "excerpt": "fINT_Mesh, fINT_Mesh+f2, fINT_Mesh"
      }
    ]
  },
  "ISS_gear": {
    "GMF": 1200
  },
  "HSS_gear": {
    "GMF": 1800
  },
  "high_speed_stage_GMF": 660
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
  "HSS_A1": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45,
    "roller_defect_hz_1800rpm": 10.44,
    "outer_race_hz_1800rpm": 12.7,
    "inner_race_hz_1800rpm": 15.3
  },
  "HSS_A2": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "HSS_B": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "intermediate_shaft_upwind_BPFI": {
    "frequency_hz": 73,
    "description": "Ball Pass Frequency Inner race for intermediate shaft upwind bearing"
  },
  "high_speed_shaft_downwind_BPFI": {
    "frequency_hz": 345,
    "description": "Ball Pass Frequency Inner race for high speed shaft downwind bearing"
  },
  "planet_carrier_upwind_BPFO": {
    "frequency_hz": null,
    "description": "Ball Pass Frequency Outer race for planet carrier upwind bearing (frequency not explicitly given)"
  },
  "ISS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "ISS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  }
}
```

### append to `envelope_bands_hz`

```json
[]
```

## File: `analysis_tool_catalog.json`

_The provided document segment describes bearing damage mechanisms and failure modes but does not contain any information about specific gearbox components, sensors (AN3‑AN10), frequencies, or damage history relevant to the current knowledge base. Consequently, no updates to existing structures such as bibliography, failure modes, or reasoning rules are required beyond acknowledging the source._

### merge `tools` (+ [])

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
  },
  "sideband_kurtosis": {
    "id": "sideband_kurtosis",
    "name": "Sideband & Kurtosis Analyzer",
    "domain": "frequency_domain"
  },
  "envelope_detection": {
    "id": "envelope_detection",
    "name": "Envelope Detector",
    "domain": "time_domain"
  },
  "envelope": {
    "id": "envelope",
    "name": "Envelope Analysis",
    "domain": "frequency_domain"
  }
}
```

### append to `screening_sequence`

```json
[
  "rms",
  "envelope_detection",
  "sideband_kurtosis",
  "rms",
  "envelope"
]
```

## File: `sources_bibliography.json`

_The source document provides concise definitions for numerous bearing damage types (e.g., Peeling L4632‑L4636, Pitting L4640‑L4646, Plastic Deformation L4647‑L4650, Polishing Wear L4655‑L4658, Premature Fatigue L4660‑L4663, Rehardening L4667‑L4670, Rolling Contact Fatigue L4694‑L4699, Scoring L4721‑L4728, Spalling L4764‑L4771, Thermal Cracking L4785‑L4791, White Etching Cracks L4821‑L4828). These definitions have been added as new failure mode entries with appropriate names and descriptions, while symptoms and recommended actions are left empty pending further domain‑specific guidance._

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `gear_failures.json`

_The source document provides concise definitions for numerous bearing damage types (e.g., Peeling L4632‑L4636, Pitting L4640‑L4646, Plastic Deformation L4647‑L4650, Polishing Wear L4655‑L4658, Premature Fatigue L4660‑L4663, Rehardening L4667‑L4670, Rolling Contact Fatigue L4694‑L4699, Scoring L4721‑L4728, Spalling L4764‑L4771, Thermal Cracking L4785‑L4791, White Etching Cracks L4821‑L4828). These definitions have been added as new failure mode entries with appropriate names and descriptions, while symptoms and recommended actions are left empty pending further domain‑specific guidance._

### merge `failure_modes` (+ ['peeling', 'pitting', 'plastic_deformation', 'polishing_wear', 'premature_fatigue', 'rehardening', 'rolling_contact_fatigue', 'scoring', 'spalling', 'thermal_cracking', 'white_etching_cracks'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `sources_bibliography.json`

_The source document provides bearing characteristic frequencies (RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, FTF 2.4 Hz) and explains that envelope analysis reveals faults via peaks at these frequencies (L224‑L228). This supports adding failure modes, frequency references, a hypothesis rule, and bibliography entry._

### merge `sources` (+ ['envelope_analysis_2026'])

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `hypothesis_rules.json`

_The source document provides bearing characteristic frequencies (RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, FTF 2.4 Hz) and explains that envelope analysis reveals faults via peaks at these frequencies (L224‑L228). This supports adding failure modes, frequency references, a hypothesis rule, and bibliography entry._

### append to `hypothesis_rules`

```json
[
  {
    "rule_id": "R1",
    "description": "Elevated SER on AN7 indicates scuffing of the high\u2011speed stage gear."
  },
  {
    "id": "HR_BearingH_WaveletEnvelope",
    "failure_mode": "Bearing H Fretting Corrosion",
    "component": "Bearing H",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at ball pass frequency (BPFI) around 218\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensor AN3 shows a clear BPFI peak indicating bearing H defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3475,
        "line_end": 3479,
        "excerpt": "Using the wavelet enveloping technique ... vibration data of the tested gearbox ... sensor AN3 (close to bearing H) ... bearing H is considered defective."
      }
    ]
  },
  {
    "id": "HR_BearingD_WaveletEnvelope",
    "failure_mode": "Bearing D Assembly Damage",
    "component": "Bearing D",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN8"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at BPFI around 345\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensors AN6 and AN8 shows BPFI peak indicating bearing D defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3503,
        "line_end": 3505,
        "excerpt": "Figure 7.7 shows the wavelet enveloping spectrum of data measured by sensor AN6 (adjacent to bearing D) ... bearing D fBPFI identified."
      }
    ]
  },
  {
    "id": "planetary_divisible_by_three_fault_pattern",
    "failure_mode": "Gear tooth scuffing",
    "component": "planetary_stage",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "spectral",
        "sideband"
      ],
      "conditions": [
        "tooth_number_divisible_by_three"
      ]
    },
    "note": "Fault pattern repeats every third tooth on all three planets because all planetary component tooth counts are divisible by three."
  },
  {
    "id": "envelope_bearing_peak_rule",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "bearing_ball_fault",
      "bearing_cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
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
        "envelope"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Detects bearing faults when envelope spectrum shows peaks at RPFO, BPFI, BSF, or FTF."
  },
  {
    "id": "low_speed_displacement_concern",
    "failure_mode": "excessive_bearing_housing_displacement",
    "component": "bearing_housing",
    "source_ids": [
      "ISO-20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "velocity_transducer",
        "displacement_calculation"
      ],
      "conditions": [
        "low_rotational_speed",
        "constant_rms_velocity"
      ]
    },
    "note": "Rule captures the situation described where a constant RMS velocity yields increasing displacement as speed drops, potentially endangering ancillary equipment."
  },
  {
    "id": "ims_weak_signature_an6",
    "failure_mode": "IMS gear mesh damage",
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
        "RMS"
      ],
      "conditions": [
        "weak single-file vibration signature"
      ]
    },
    "note": "Round-robin studies reported weak signatures on AN6 for intermediate-speed gear mesh damage."
  },
  {
    "id": "hs_scuffing_harmonics_an7",
    "failure_mode": "High-speed stage scuffing",
    "component": "high_speed_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN9"
      ],
      "analyses": [
        "Spectral",
        "Envelope"
      ],
      "conditions": [
        "elevated gear mesh harmonics near 660\u202fHz",
        "sideband energy ratio growth"
      ]
    },
    "note": "High\u2011speed scuffing is associated with elevated mesh harmonics near 660\u202fHz on AN7 and envelope peaks on AN9 for bearing defects."
  },
  {
    "id": "tacho_ratio_gearbox_input_speed",
    "failure_mode": "gear_ratio_mismatch",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "tacho"
      ],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho measured on output shaft"
      ]
    },
    "note": "Use tacho ratio of input teeth/output teeth (63/26) to convert output RPM to input RPM."
  }
]
```

## File: `gear_failures.json`

_The source document provides bearing characteristic frequencies (RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, FTF 2.4 Hz) and explains that envelope analysis reveals faults via peaks at these frequencies (L224‑L228). This supports adding failure modes, frequency references, a hypothesis rule, and bibliography entry._

### merge `failure_modes` (+ ['bearing_outer_race_fault', 'bearing_inner_race_fault', 'bearing_ball_fault', 'bearing_cage_fault'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `reasoning.json`

_The source document provides bearing characteristic frequencies (RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, FTF 2.4 Hz) and explains that envelope analysis reveals faults via peaks at these frequencies (L224‑L228). This supports adding failure modes, frequency references, a hypothesis rule, and bibliography entry._

### merge `chains` (+ ['envelope_bearing_peak_rule'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "R1": {
    "summary": "If sensor AN7 records a sideband energy ratio (SER) above the diagnostic threshold, the high\u2011speed stage gear is likely experiencing scuffing damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Sensor AN7 (radial HSS) provides a sideband energy ratio metric (SER)."
      },
      {
        "kind": "condition_check",
        "text": "SER value exceeds the predefined fault threshold."
      },
      {
        "kind": "inference",
        "text": "Elevated SER on the high\u2011speed stage indicates gear meshing degradation, which is associated with scuffing damage on the HSS gear."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 889,
        "line_end": 891,
        "excerpt": "For gear damage detection, the sideband distributions were used to estimate the gear meshing condition and a sideband energy ratio was used to qualitatively evaluate the gear damage."
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 834,
        "line_end": 836,
        "excerpt": "Damage #1 HSS Gear Set Scuffing"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 777,
        "line_end": 785,
        "excerpt": "AN7 HSS radial"
      }
    ]
  },
  "envelope_bearing_peak_rule": {
    "summary": "The envelope analysis described in the source shows that bearing faults manifest as peaks at characteristic frequencies (RPFO, BPFI, BSF, FTF). Therefore, when envelope spectrum from any sensor exhibits such peaks, a bearing fault is inferred.",
    "steps": [
      {
        "kind": "observation",
        "text": "Envelope spectrum contains peaks at characteristic frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Peak matches RPFO, BPFI, BSF, or FTF values from source."
      },
      {
        "kind": "inference",
        "text": "Assign corresponding bearing fault failure mode with high confidence."
      }
    ],
    "source_citations": [
      {
        "source_id": "envelope_analysis_2026",
        "document": "envelope analysis.pdf",
        "line_start": 224,
        "line_end": 228,
        "excerpt": "bearing characteristic frequencies were: RPFO 59.1Hz. BPFI 73.0Hz. BSF 51.0Hz. and FTF 2.4Hz"
      }
    ]
  },
  "low_speed_displacement_concern": {
    "summary": "The ISO 20816\u20112:2017 standard explains that for a constant RMS velocity of 4.5\u202fmm/s, the associated displacement rises sharply as speed falls, especially for once\u2011per\u2011revolution components such as unbalance. This can make displacement a concern at low speeds even when velocity criteria are met, prompting the need for action if displacement becomes excessive.",
    "steps": [
      {
        "kind": "observation",
        "text": "Figure D.1 shows displacement increasing with decreasing speed for a constant RMS velocity (L896\u2011L898)."
      },
      {
        "kind": "observation",
        "text": "The text notes that dynamic forces may be acceptable but displacement can be of concern for ancillary equipment at lower speeds (L902\u2011L904)."
      },
      {
        "kind": "condition_check",
        "text": "If significant vibration velocities are recorded at low speed and are outside normal ranges, action is required (L909\u2011L912)."
      },
      {
        "kind": "inference",
        "text": "Therefore, a rule linking low\u2011speed high displacement to potential bearing housing issues is justified."
      }
    ],
    "source_citations": [
      {
        "source_id": "ISO-20816-2-2017",
        "document": "ISO-20816-2-2017.pdf",
        "line_start": 894,
        "line_end": 902,
        "excerpt": "Figure D.1 ... shows how a constant velocity transposes to displacement at different speeds and demonstrates how a constant velocity criterion can lead to a pro
```

## File: `frequency_reference.json`

_The source document provides bearing characteristic frequencies (RPFO 59.1 Hz, BPFI 73.0 Hz, BSF 51.0 Hz, FTF 2.4 Hz) and explains that envelope analysis reveals faults via peaks at these frequencies (L224‑L228). This supports adding failure modes, frequency references, a hypothesis rule, and bibliography entry._

### merge `bearing_defect_frequencies` (+ ['RPFO', 'BPFI', 'BSF', 'FTF'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HSS_A1": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45,
    "roller_defect_hz_1800rpm": 10.44,
    "outer_race_hz_1800rpm": 12.7,
    "inner_race_hz_1800rpm": 15.3
  },
  "HSS_A2": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "HSS_B": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "intermediate_shaft_upwind_BPFI": {
    "frequency_hz": 73,
    "description": "Ball Pass Frequency Inner race for intermediate shaft upwind bearing"
  },
  "high_speed_shaft_downwind_BPFI": {
    "frequency_hz": 345,
    "description": "Ball Pass Frequency Inner race for high speed shaft downwind bearing"
  },
  "planet_carrier_upwind_BPFO": {
    "frequency_hz": null,
    "description": "Ball Pass Frequency Outer race for planet carrier upwind bearing (frequency not explicitly given)"
  },
  "ISS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "ISS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  }
}
```

## File: `sources_bibliography.json`

_The source document provides a complete citation for the GridFM paper (title, author contributions, publication year, journal, and DOI) in lines L1193‑L1195 and the DOI reference in lines L1256‑L1259, which can be added to the bibliography._

### merge `sources` (+ ['gridfm_2026'])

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `sources_bibliography.json`

_The source document contains the ISO 20816-1:2016 standard (see lines L22‑L23) which defines measurement and evaluation practices for machine vibration; this bibliographic entry is added to support future reasoning about vibration analysis._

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `sources_bibliography.json`

_The ISO 20816‑2:2017 standard lists the rated speeds for land‑based gas and steam turbines (1 500, 1 800, 3 000 and 3 600 r/min) (L10‑L12) and provides the corresponding shaft rotational frequencies (rpm/60) as well as vibration velocity zone boundaries for non‑rotating parts in Table A.1 (L770‑L773). These extracted facts are used to create the bibliography entry and populate the frequency reference data._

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `frequency_reference.json`

_The ISO 20816‑2:2017 standard lists the rated speeds for land‑based gas and steam turbines (1 500, 1 800, 3 000 and 3 600 r/min) (L10‑L12) and provides the corresponding shaft rotational frequencies (rpm/60) as well as vibration velocity zone boundaries for non‑rotating parts in Table A.1 (L770‑L773). These extracted facts are used to create the bibliography entry and populate the frequency reference data._

### merge `operating_points` (+ ['1500_rpm', '1800_rpm', '3000_rpm', '3600_rpm'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "1500_rpm": {
    "speed_hz": 25
  },
  "1800_rpm": {
    "speed_hz": 30
  },
  "3000_rpm": {
    "speed_hz": 50
  },
  "3600_rpm": {
    "speed_hz": 60
  }
}
```

### merge `shaft_frequencies` (+ ['1500_rpm', '1800_rpm', '3000_rpm', '3600_rpm'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "1500_rpm": 25,
  "1800_rpm": 30,
  "3000_rpm": 50,
  "3600_rpm": 60,
  "measurement_range_hz": [
    2,
    500
  ],
  "note": "Shaft displacement frequency measurement range (2\u202fHz to at least 500\u202fHz) as specified in ISO\u202f20816\u20119:2020, \u00a75.2 L277\u2011L280."
}
```

### merge `gear_mesh_frequencies` (+ [])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "planet_ring": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    },
    "sun_planet": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    }
  },
  "intermediate_stage": {
    "sun_shaft_intermediate": {
      "hz_1800rpm": 10350.0,
      "hz_1200rpm": 172.5
    }
  },
  "high_speed_stage": {
    "intermediate_hss": {
      "hz_1800rpm": 39600.0,
      "hz_1200rpm": 660.0
    }
  },
  "fHS_Mesh": {
    "description": "High\u2011speed stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3271,
        "line_end": 3284,
        "excerpt": "fHS_Mesh, fHS_Mesh+f2, fHS_Mesh-f2, ... 2*fHS_Mesh"
      }
    ]
  },
  "fINT_Mesh": {
    "description": "Intermediate stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3284,
        "line_end": 3288,
        "excerpt": "fINT_Mesh, fINT_Mesh+f2, fINT_Mesh"
      }
    ]
  },
  "ISS_gear": {
    "GMF": 1200
  },
  "HSS_gear": {
    "GMF": 1800
  },
  "high_speed_stage_GMF": 660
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
  "HSS_A1": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45,
    "roller_defect_hz_1800rpm": 10.44,
    "outer_race_hz_1800rpm": 12.7,
    "inner_race_hz_1800rpm": 15.3
  },
  "HSS_A2": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "HSS_B": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "intermediate_shaft_upwind_BPFI": {
    "frequency_hz": 73,
    "description": "Ball Pass Frequency Inner race for intermediate shaft upwind bearing"
  },
  "high_speed_shaft_downwind_BPFI": {
    "frequency_hz": 345,
    "description": "Ball Pass Frequency Inner race for high speed shaft downwind bearing"
  },
  "planet_carrier_upwind_BPFO": {
    "frequency_hz": null,
    "description": "Ball Pass Frequency Outer race for planet carrier upwind bearing (frequency not explicitly given)"
  },
  "ISS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "ISS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  }
}
```

### append to `envelope_bands_hz`

```json
[]
```

## File: `sources_bibliography.json`

_The source ISO‑20816‑2:2017 explicitly describes how constant RMS velocity leads to increasing displacement at lower speeds (L896‑L902) and flags displacement concerns for bearing housings and attached equipment (L902‑L904). It also advises taking action when low‑speed velocities are abnormal (L909‑L912). These statements support the addition of a hypothesis rule, a failure mode, and related reasoning._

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `hypothesis_rules.json`

_The source ISO‑20816‑2:2017 explicitly describes how constant RMS velocity leads to increasing displacement at lower speeds (L896‑L902) and flags displacement concerns for bearing housings and attached equipment (L902‑L904). It also advises taking action when low‑speed velocities are abnormal (L909‑L912). These statements support the addition of a hypothesis rule, a failure mode, and related reasoning._

### append to `hypothesis_rules`

```json
[
  {
    "rule_id": "R1",
    "description": "Elevated SER on AN7 indicates scuffing of the high\u2011speed stage gear."
  },
  {
    "id": "HR_BearingH_WaveletEnvelope",
    "failure_mode": "Bearing H Fretting Corrosion",
    "component": "Bearing H",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at ball pass frequency (BPFI) around 218\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensor AN3 shows a clear BPFI peak indicating bearing H defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3475,
        "line_end": 3479,
        "excerpt": "Using the wavelet enveloping technique ... vibration data of the tested gearbox ... sensor AN3 (close to bearing H) ... bearing H is considered defective."
      }
    ]
  },
  {
    "id": "HR_BearingD_WaveletEnvelope",
    "failure_mode": "Bearing D Assembly Damage",
    "component": "Bearing D",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN8"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at BPFI around 345\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensors AN6 and AN8 shows BPFI peak indicating bearing D defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3503,
        "line_end": 3505,
        "excerpt": "Figure 7.7 shows the wavelet enveloping spectrum of data measured by sensor AN6 (adjacent to bearing D) ... bearing D fBPFI identified."
      }
    ]
  },
  {
    "id": "planetary_divisible_by_three_fault_pattern",
    "failure_mode": "Gear tooth scuffing",
    "component": "planetary_stage",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "spectral",
        "sideband"
      ],
      "conditions": [
        "tooth_number_divisible_by_three"
      ]
    },
    "note": "Fault pattern repeats every third tooth on all three planets because all planetary component tooth counts are divisible by three."
  },
  {
    "id": "envelope_bearing_peak_rule",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "bearing_ball_fault",
      "bearing_cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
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
        "envelope"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Detects bearing faults when envelope spectrum shows peaks at RPFO, BPFI, BSF, or FTF."
  },
  {
    "id": "low_speed_displacement_concern",
    "failure_mode": "excessive_bearing_housing_displacement",
    "component": "bearing_housing",
    "source_ids": [
      "ISO-20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "velocity_transducer",
        "displacement_calculation"
      ],
      "conditions": [
        "low_rotational_speed",
        "constant_rms_velocity"
      ]
    },
    "note": "Rule captures the situation described where a constant RMS velocity yields increasing displacement as speed drops, potentially endangering ancillary equipment."
  },
  {
    "id": "ims_weak_signature_an6",
    "failure_mode": "IMS gear mesh damage",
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
        "RMS"
      ],
      "conditions": [
        "weak single-file vibration signature"
      ]
    },
    "note": "Round-robin studies reported weak signatures on AN6 for intermediate-speed gear mesh damage."
  },
  {
    "id": "hs_scuffing_harmonics_an7",
    "failure_mode": "High-speed stage scuffing",
    "component": "high_speed_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN9"
      ],
      "analyses": [
        "Spectral",
        "Envelope"
      ],
      "conditions": [
        "elevated gear mesh harmonics near 660\u202fHz",
        "sideband energy ratio growth"
      ]
    },
    "note": "High\u2011speed scuffing is associated with elevated mesh harmonics near 660\u202fHz on AN7 and envelope peaks on AN9 for bearing defects."
  },
  {
    "id": "tacho_ratio_gearbox_input_speed",
    "failure_mode": "gear_ratio_mismatch",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "tacho"
      ],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho measured on output shaft"
      ]
    },
    "note": "Use tacho ratio of input teeth/output teeth (63/26) to convert output RPM to input RPM."
  }
]
```

## File: `gear_failures.json`

_The source ISO‑20816‑2:2017 explicitly describes how constant RMS velocity leads to increasing displacement at lower speeds (L896‑L902) and flags displacement concerns for bearing housings and attached equipment (L902‑L904). It also advises taking action when low‑speed velocities are abnormal (L909‑L912). These statements support the addition of a hypothesis rule, a failure mode, and related reasoning._

### merge `failure_modes` (+ ['excessive_bearing_housing_displacement'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `reasoning.json`

_The source ISO‑20816‑2:2017 explicitly describes how constant RMS velocity leads to increasing displacement at lower speeds (L896‑L902) and flags displacement concerns for bearing housings and attached equipment (L902‑L904). It also advises taking action when low‑speed velocities are abnormal (L909‑L912). These statements support the addition of a hypothesis rule, a failure mode, and related reasoning._

### merge `chains` (+ ['low_speed_displacement_concern'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "R1": {
    "summary": "If sensor AN7 records a sideband energy ratio (SER) above the diagnostic threshold, the high\u2011speed stage gear is likely experiencing scuffing damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Sensor AN7 (radial HSS) provides a sideband energy ratio metric (SER)."
      },
      {
        "kind": "condition_check",
        "text": "SER value exceeds the predefined fault threshold."
      },
      {
        "kind": "inference",
        "text": "Elevated SER on the high\u2011speed stage indicates gear meshing degradation, which is associated with scuffing damage on the HSS gear."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 889,
        "line_end": 891,
        "excerpt": "For gear damage detection, the sideband distributions were used to estimate the gear meshing condition and a sideband energy ratio was used to qualitatively evaluate the gear damage."
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 834,
        "line_end": 836,
        "excerpt": "Damage #1 HSS Gear Set Scuffing"
      },
      {
        "source_id": "src_1048981",
        "document": "1048981.pdf",
        "line_start": 777,
        "line_end": 785,
        "excerpt": "AN7 HSS radial"
      }
    ]
  },
  "envelope_bearing_peak_rule": {
    "summary": "The envelope analysis described in the source shows that bearing faults manifest as peaks at characteristic frequencies (RPFO, BPFI, BSF, FTF). Therefore, when envelope spectrum from any sensor exhibits such peaks, a bearing fault is inferred.",
    "steps": [
      {
        "kind": "observation",
        "text": "Envelope spectrum contains peaks at characteristic frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Peak matches RPFO, BPFI, BSF, or FTF values from source."
      },
      {
        "kind": "inference",
        "text": "Assign corresponding bearing fault failure mode with high confidence."
      }
    ],
    "source_citations": [
      {
        "source_id": "envelope_analysis_2026",
        "document": "envelope analysis.pdf",
        "line_start": 224,
        "line_end": 228,
        "excerpt": "bearing characteristic frequencies were: RPFO 59.1Hz. BPFI 73.0Hz. BSF 51.0Hz. and FTF 2.4Hz"
      }
    ]
  },
  "low_speed_displacement_concern": {
    "summary": "The ISO 20816\u20112:2017 standard explains that for a constant RMS velocity of 4.5\u202fmm/s, the associated displacement rises sharply as speed falls, especially for once\u2011per\u2011revolution components such as unbalance. This can make displacement a concern at low speeds even when velocity criteria are met, prompting the need for action if displacement becomes excessive.",
    "steps": [
      {
        "kind": "observation",
        "text": "Figure D.1 shows displacement increasing with decreasing speed for a constant RMS velocity (L896\u2011L898)."
      },
      {
        "kind": "observation",
        "text": "The text notes that dynamic forces may be acceptable but displacement can be of concern for ancillary equipment at lower speeds (L902\u2011L904)."
      },
      {
        "kind": "condition_check",
        "text": "If significant vibration velocities are recorded at low speed and are outside normal ranges, action is required (L909\u2011L912)."
      },
      {
        "kind": "inference",
        "text": "Therefore, a rule linking low\u2011speed high displacement to potential bearing housing issues is justified."
      }
    ],
    "source_citations": [
      {
        "source_id": "ISO-20816-2-2017",
        "document": "ISO-20816-2-2017.pdf",
        "line_start": 894,
        "line_end": 902,
        "excerpt": "Figure D.1 ... shows how a constant velocity transposes to displacement at different speeds and demonstrates how a constant velocity criterion can lead to a pro
```

## File: `sources_bibliography.json`

_Derived from ISO-20816-3-2022.pdf_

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `sources_bibliography.json`

_The standard states that it is applicable to land‑based gas turbines with fluid‑film bearings and power outputs greater than 3 MW, operating between 3000 r/min and 30000 r/min (see L146‑L152). It also describes that vibration measurements should be taken on bearing caps or pedestals in two orthogonal radial directions (see L241‑L247)._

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `sources_bibliography.json`

_The ISO‑20816‑9:2020 standard defines the required measurement frequency ranges for shaft displacement (2‑500 Hz) and housing velocity (10‑2000 Hz) and acceleration (10‑5000 Hz) (see lines L277‑L282). These quantitative limits are added to the frequency reference section, and the standard itself is added to the bibliography._

### merge `sources` (+ ['ISO-20816-9-2020'])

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `frequency_reference.json`

_The ISO‑20816‑9:2020 standard defines the required measurement frequency ranges for shaft displacement (2‑500 Hz) and housing velocity (10‑2000 Hz) and acceleration (10‑5000 Hz) (see lines L277‑L282). These quantitative limits are added to the frequency reference section, and the standard itself is added to the bibliography._

### merge `shaft_frequencies` (+ ['measurement_range_hz', 'note'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "1500_rpm": 25,
  "1800_rpm": 30,
  "3000_rpm": 50,
  "3600_rpm": 60,
  "measurement_range_hz": [
    2,
    500
  ],
  "note": "Shaft displacement frequency measurement range (2\u202fHz to at least 500\u202fHz) as specified in ISO\u202f20816\u20119:2020, \u00a75.2 L277\u2011L280."
}
```

### merge `housing_frequencies` (+ ['velocity_range_hz', 'acceleration_range_hz', 'note'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "velocity_range_hz": [
    10,
    2000
  ],
  "acceleration_range_hz": [
    10,
    5000
  ],
  "note": "Housing velocity frequency range (10\u202fHz to at least 2\u202f000\u202fHz) and acceleration range (10\u202fHz to 5\u202f000\u202fHz) as specified in ISO\u202f20816\u20119:2020, \u00a75.2 L279\u2011L282."
}
```

## File: `sources_bibliography.json`

_The benchmark description (L7) identifies accelerometers AN3‑AN10 covering planetary, intermediate, and high‑speed stages. Weak IMS signatures on AN6 are noted (L15). High‑speed scuffing indicators—elevated mesh harmonics near 660 Hz on AN7 and envelope peaks on AN9—are described (L19‑L20). Bearing vs gear discrimination details (L21‑L23) support adding bearing catalog entries and frequency references._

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `hypothesis_rules.json`

_The benchmark description (L7) identifies accelerometers AN3‑AN10 covering planetary, intermediate, and high‑speed stages. Weak IMS signatures on AN6 are noted (L15). High‑speed scuffing indicators—elevated mesh harmonics near 660 Hz on AN7 and envelope peaks on AN9—are described (L19‑L20). Bearing vs gear discrimination details (L21‑L23) support adding bearing catalog entries and frequency references._

### append to `hypothesis_rules`

```json
[
  {
    "rule_id": "R1",
    "description": "Elevated SER on AN7 indicates scuffing of the high\u2011speed stage gear."
  },
  {
    "id": "HR_BearingH_WaveletEnvelope",
    "failure_mode": "Bearing H Fretting Corrosion",
    "component": "Bearing H",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at ball pass frequency (BPFI) around 218\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensor AN3 shows a clear BPFI peak indicating bearing H defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3475,
        "line_end": 3479,
        "excerpt": "Using the wavelet enveloping technique ... vibration data of the tested gearbox ... sensor AN3 (close to bearing H) ... bearing H is considered defective."
      }
    ]
  },
  {
    "id": "HR_BearingD_WaveletEnvelope",
    "failure_mode": "Bearing D Assembly Damage",
    "component": "Bearing D",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN8"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at BPFI around 345\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensors AN6 and AN8 shows BPFI peak indicating bearing D defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3503,
        "line_end": 3505,
        "excerpt": "Figure 7.7 shows the wavelet enveloping spectrum of data measured by sensor AN6 (adjacent to bearing D) ... bearing D fBPFI identified."
      }
    ]
  },
  {
    "id": "planetary_divisible_by_three_fault_pattern",
    "failure_mode": "Gear tooth scuffing",
    "component": "planetary_stage",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "spectral",
        "sideband"
      ],
      "conditions": [
        "tooth_number_divisible_by_three"
      ]
    },
    "note": "Fault pattern repeats every third tooth on all three planets because all planetary component tooth counts are divisible by three."
  },
  {
    "id": "envelope_bearing_peak_rule",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "bearing_ball_fault",
      "bearing_cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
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
        "envelope"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Detects bearing faults when envelope spectrum shows peaks at RPFO, BPFI, BSF, or FTF."
  },
  {
    "id": "low_speed_displacement_concern",
    "failure_mode": "excessive_bearing_housing_displacement",
    "component": "bearing_housing",
    "source_ids": [
      "ISO-20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "velocity_transducer",
        "displacement_calculation"
      ],
      "conditions": [
        "low_rotational_speed",
        "constant_rms_velocity"
      ]
    },
    "note": "Rule captures the situation described where a constant RMS velocity yields increasing displacement as speed drops, potentially endangering ancillary equipment."
  },
  {
    "id": "ims_weak_signature_an6",
    "failure_mode": "IMS gear mesh damage",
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
        "RMS"
      ],
      "conditions": [
        "weak single-file vibration signature"
      ]
    },
    "note": "Round-robin studies reported weak signatures on AN6 for intermediate-speed gear mesh damage."
  },
  {
    "id": "hs_scuffing_harmonics_an7",
    "failure_mode": "High-speed stage scuffing",
    "component": "high_speed_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN9"
      ],
      "analyses": [
        "Spectral",
        "Envelope"
      ],
      "conditions": [
        "elevated gear mesh harmonics near 660\u202fHz",
        "sideband energy ratio growth"
      ]
    },
    "note": "High\u2011speed scuffing is associated with elevated mesh harmonics near 660\u202fHz on AN7 and envelope peaks on AN9 for bearing defects."
  },
  {
    "id": "tacho_ratio_gearbox_input_speed",
    "failure_mode": "gear_ratio_mismatch",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "tacho"
      ],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho measured on output shaft"
      ]
    },
    "note": "Use tacho ratio of input teeth/output teeth (63/26) to convert output RPM to input RPM."
  }
]
```

## File: `gear_failures.json`

_The benchmark description (L7) identifies accelerometers AN3‑AN10 covering planetary, intermediate, and high‑speed stages. Weak IMS signatures on AN6 are noted (L15). High‑speed scuffing indicators—elevated mesh harmonics near 660 Hz on AN7 and envelope peaks on AN9—are described (L19‑L20). Bearing vs gear discrimination details (L21‑L23) support adding bearing catalog entries and frequency references._

### merge `failure_modes` (+ ['IMS_damage', 'HS_scuffing'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `component_registry.json`

_The benchmark description (L7) identifies accelerometers AN3‑AN10 covering planetary, intermediate, and high‑speed stages. Weak IMS signatures on AN6 are noted (L15). High‑speed scuffing indicators—elevated mesh harmonics near 660 Hz on AN7 and envelope peaks on AN9—are described (L19‑L20). Bearing vs gear discrimination details (L21‑L23) support adding bearing catalog entries and frequency references._

### merge `stages` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage', 'low_speed_shaft'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": {
    "name": "Low speed planetary stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "stage_ims": {
    "name": "Intermediate speed stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "stage_hss": {
    "name": "High speed stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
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
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "low_speed_stage": {
    "name": "Low\u2011speed stage (LS)",
    "sensors_primary": []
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
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Carrier downwind bearing"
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
    "component_id": "HSS_pinion",
    "verified_failures": [
      "Gear tooth failure"
    ]
  },
  "damage_2": {
    "component_id": "HSS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_3": {
    "component_id": "ISS_gear",
    "verified_failures": [
      "Early gear failure"
    ]
  },
  "damage_4": {
    "component_id": "ISS_upwind_bearing",
    "verified_failures": [
      "Inner race fault"
    ]
  },
  "damage_5": {
    "component_id": "ISS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_6": {
    "component_id": "intermediate_shaft_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_7": {
    "component_id": "high_speed_shaft_downwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_8": {
    "component_id": "planet_carrier_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_OUTER_RACE"
    ]
  }
}
```

## File: `sensor_locations.json`

_The benchmark description (L7) identifies accelerometers AN3‑AN10 covering planetary, intermediate, and high‑speed stages. Weak IMS signatures on AN6 are noted (L15). High‑speed scuffing indicators—elevated mesh harmonics near 660 Hz on AN7 and envelope peaks on AN9—are described (L19‑L20). Bearing vs gear discrimination details (L21‑L23) support adding bearing catalog entries and frequency references._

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
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "Low\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "Intermediate\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "High\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "High\u2011Speed Shaft upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "High\u2011Speed Shaft downwind bearing",
    "direction": "radial"
  },
  "AN10": {
    "location": "Carrier downwind bearing",
    "monitoring_region": "Planet carrier downwind bearing",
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
  "stage_ls": [
    "AN3",
    "AN4",
    "AN5",
    "AN10"
  ],
  "stage_ims": [
    "AN6"
  ],
  "stage_hss": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "low_speed_stage": [
    "AN5"
  ],
  "bearing_H_stage": [
    "AN3"
  ],
  "bearing_D_stage": [
    "AN6"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `bearing_catalog.json`

_The benchmark description (L7) identifies accelerometers AN3‑AN10 covering planetary, intermediate, and high‑speed stages. Weak IMS signatures on AN6 are noted (L15). High‑speed scuffing indicators—elevated mesh harmonics near 660 Hz on AN7 and envelope peaks on AN9—are described (L19‑L20). Bearing vs gear discrimination details (L21‑L23) support adding bearing catalog entries and frequency references._

### merge `high_speed_shaft` (+ ['HS_Bearing_1'])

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
  },
  "HS_Bearing_1": {
    "type": "roller bearing",
    "monitored_by_sensors": [
      "AN9"
    ]
  }
}
```

## File: `frequency_reference.json`

_The benchmark description (L7) identifies accelerometers AN3‑AN10 covering planetary, intermediate, and high‑speed stages. Weak IMS signatures on AN6 are noted (L15). High‑speed scuffing indicators—elevated mesh harmonics near 660 Hz on AN7 and envelope peaks on AN9—are described (L19‑L20). Bearing vs gear discrimination details (L21‑L23) support adding bearing catalog entries and frequency references._

### merge `gear_mesh_frequencies` (+ ['high_speed_stage_GMF'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "planet_ring": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    },
    "sun_planet": {
      "hz_1800rpm": 3048.2,
      "hz_1200rpm": 36.45
    }
  },
  "intermediate_stage": {
    "sun_shaft_intermediate": {
      "hz_1800rpm": 10350.0,
      "hz_1200rpm": 172.5
    }
  },
  "high_speed_stage": {
    "intermediate_hss": {
      "hz_1800rpm": 39600.0,
      "hz_1200rpm": 660.0
    }
  },
  "fHS_Mesh": {
    "description": "High\u2011speed stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3271,
        "line_end": 3284,
        "excerpt": "fHS_Mesh, fHS_Mesh+f2, fHS_Mesh-f2, ... 2*fHS_Mesh"
      }
    ]
  },
  "fINT_Mesh": {
    "description": "Intermediate stage gear mesh frequency",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3284,
        "line_end": 3288,
        "excerpt": "fINT_Mesh, fINT_Mesh+f2, fINT_Mesh"
      }
    ]
  },
  "ISS_gear": {
    "GMF": 1200
  },
  "HSS_gear": {
    "GMF": 1800
  },
  "high_speed_stage_GMF": 660
}
```

### merge `bearing_defect_frequencies` (+ ['HS_Bearing_1_BPFO', 'HS_Bearing_1_BPFI', 'HS_Bearing_1_BSF', 'HS_Bearing_1_FTF'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "HSS_A1": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45,
    "roller_defect_hz_1800rpm": 10.44,
    "outer_race_hz_1800rpm": 12.7,
    "inner_race_hz_1800rpm": 15.3
  },
  "HSS_A2": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "HSS_B": {
    "roller_rotation_hz_1800rpm": 5.22,
    "cage_hz_1800rpm": 0.45
  },
  "intermediate_shaft_upwind_BPFI": {
    "frequency_hz": 73,
    "description": "Ball Pass Frequency Inner race for intermediate shaft upwind bearing"
  },
  "high_speed_shaft_downwind_BPFI": {
    "frequency_hz": 345,
    "description": "Ball Pass Frequency Inner race for high speed shaft downwind bearing"
  },
  "planet_carrier_upwind_BPFO": {
    "frequency_hz": null,
    "description": "Ball Pass Frequency Outer race for planet carrier upwind bearing (frequency not explicitly given)"
  },
  "ISS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "ISS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_upwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  },
  "HSS_downwind_bearing": {
    "BPFO": 172,
    "BPFI": 344
  }
}
```

### append to `envelope_bands_hz`

```json
[]
```

## File: `analysis_tool_catalog.json`

_The benchmark description (L7) identifies accelerometers AN3‑AN10 covering planetary, intermediate, and high‑speed stages. Weak IMS signatures on AN6 are noted (L15). High‑speed scuffing indicators—elevated mesh harmonics near 660 Hz on AN7 and envelope peaks on AN9—are described (L19‑L20). Bearing vs gear discrimination details (L21‑L23) support adding bearing catalog entries and frequency references._

### merge `tools` (+ ['rms', 'envelope'])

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
  },
  "sideband_kurtosis": {
    "id": "sideband_kurtosis",
    "name": "Sideband & Kurtosis Analyzer",
    "domain": "frequency_domain"
  },
  "envelope_detection": {
    "id": "envelope_detection",
    "name": "Envelope Detector",
    "domain": "time_domain"
  },
  "envelope": {
    "id": "envelope",
    "name": "Envelope Analysis",
    "domain": "frequency_domain"
  }
}
```

### append to `screening_sequence`

```json
[
  "rms",
  "envelope_detection",
  "sideband_kurtosis",
  "rms",
  "envelope"
]
```

## File: `sources_bibliography.json`

_The document (L5-L6, L31-L32) states the solution is ideal for 4MW+ gearboxes using journal bearings and lists compatible oil sensors, providing a source to cite for these capabilities._

### merge `sources` (+ ['oil_vibration_condition_monitoring_2026'])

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `sources_bibliography.json`

_The document explains that when the tacho signal is taken from the gearbox output shaft, the gear ratio must be entered as a tacho ratio (input teeth/output teeth = 63/26) to refer RPM to the input shaft (L179-L182)._

### merge `sources` (+ ['order_tracking_1995'])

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `hypothesis_rules.json`

_The document explains that when the tacho signal is taken from the gearbox output shaft, the gear ratio must be entered as a tacho ratio (input teeth/output teeth = 63/26) to refer RPM to the input shaft (L179-L182)._

### append to `hypothesis_rules`

```json
[
  {
    "rule_id": "R1",
    "description": "Elevated SER on AN7 indicates scuffing of the high\u2011speed stage gear."
  },
  {
    "id": "HR_BearingH_WaveletEnvelope",
    "failure_mode": "Bearing H Fretting Corrosion",
    "component": "Bearing H",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at ball pass frequency (BPFI) around 218\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensor AN3 shows a clear BPFI peak indicating bearing H defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3475,
        "line_end": 3479,
        "excerpt": "Using the wavelet enveloping technique ... vibration data of the tested gearbox ... sensor AN3 (close to bearing H) ... bearing H is considered defective."
      }
    ]
  },
  {
    "id": "HR_BearingD_WaveletEnvelope",
    "failure_mode": "Bearing D Assembly Damage",
    "component": "Bearing D",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN8"
      ],
      "analyses": [
        "wavelet_envelope"
      ],
      "conditions": [
        "peak at BPFI around 345\u202fHz"
      ]
    },
    "note": "Wavelet envelope spectrum from sensors AN6 and AN8 shows BPFI peak indicating bearing D defect.",
    "source_citations": [
      {
        "source_id": "1048981.pdf",
        "document": "1048981.pdf",
        "line_start": 3503,
        "line_end": 3505,
        "excerpt": "Figure 7.7 shows the wavelet enveloping spectrum of data measured by sensor AN6 (adjacent to bearing D) ... bearing D fBPFI identified."
      }
    ]
  },
  {
    "id": "planetary_divisible_by_three_fault_pattern",
    "failure_mode": "Gear tooth scuffing",
    "component": "planetary_stage",
    "source_ids": [
      "1048981.pdf"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN6",
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "spectral",
        "sideband"
      ],
      "conditions": [
        "tooth_number_divisible_by_three"
      ]
    },
    "note": "Fault pattern repeats every third tooth on all three planets because all planetary component tooth counts are divisible by three."
  },
  {
    "id": "envelope_bearing_peak_rule",
    "failure_mode": [
      "bearing_outer_race_fault",
      "bearing_inner_race_fault",
      "bearing_ball_fault",
      "bearing_cage_fault"
    ],
    "component": "rolling_element_bearing",
    "source_ids": [
      "envelope_analysis_2026"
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
        "envelope"
      ],
      "conditions": [
        "peak_at_characteristic_frequency"
      ]
    },
    "note": "Detects bearing faults when envelope spectrum shows peaks at RPFO, BPFI, BSF, or FTF."
  },
  {
    "id": "low_speed_displacement_concern",
    "failure_mode": "excessive_bearing_housing_displacement",
    "component": "bearing_housing",
    "source_ids": [
      "ISO-20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "velocity_transducer",
        "displacement_calculation"
      ],
      "conditions": [
        "low_rotational_speed",
        "constant_rms_velocity"
      ]
    },
    "note": "Rule captures the situation described where a constant RMS velocity yields increasing displacement as speed drops, potentially endangering ancillary equipment."
  },
  {
    "id": "ims_weak_signature_an6",
    "failure_mode": "IMS gear mesh damage",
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
        "RMS"
      ],
      "conditions": [
        "weak single-file vibration signature"
      ]
    },
    "note": "Round-robin studies reported weak signatures on AN6 for intermediate-speed gear mesh damage."
  },
  {
    "id": "hs_scuffing_harmonics_an7",
    "failure_mode": "High-speed stage scuffing",
    "component": "high_speed_stage",
    "source_ids": [
      "nrel_grc_benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN9"
      ],
      "analyses": [
        "Spectral",
        "Envelope"
      ],
      "conditions": [
        "elevated gear mesh harmonics near 660\u202fHz",
        "sideband energy ratio growth"
      ]
    },
    "note": "High\u2011speed scuffing is associated with elevated mesh harmonics near 660\u202fHz on AN7 and envelope peaks on AN9 for bearing defects."
  },
  {
    "id": "tacho_ratio_gearbox_input_speed",
    "failure_mode": "gear_ratio_mismatch",
    "component": "gearbox",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "tacho"
      ],
      "analyses": [
        "order_tracking"
      ],
      "conditions": [
        "tacho measured on output shaft"
      ]
    },
    "note": "Use tacho ratio of input teeth/output teeth (63/26) to convert output RPM to input RPM."
  }
]
```

## File: `gear_failures.json`

_The guide states that accelerometers exposed to temperatures above their rating become desensitized and produce worthless data (L2455-L2457)._

### merge `failure_modes` (+ ['fm_accel_temp'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "scuffing": {
    "name": "Scuffing",
    "description": "Severe surface damage characterized by material removal and roughening of gear tooth surfaces.",
    "symptoms": [
      "High sideband energy ratio (SER) above normal levels",
      "Modulated gear mesh order with large amplitude",
      "Visual inspection shows severe scuffing on gear teeth"
    ],
    "recommended_actions": [
      "Inspect gear teeth for wear and replace if necessary",
      "Re\u2011evaluate lubrication regime",
      "Monitor SER trends for early detection"
    ]
  },
  "fretting_corrosion": {
    "name": "Fretting Corrosion",
    "description": "Localized corrosion caused by repeated micro\u2011movements between contacting surfaces, often on bearing races or gear teeth.",
    "symptoms": [
      "Presence of corrosion pits on bearing inner race or gear surfaces",
      "Low\u2011amplitude high\u2011frequency vibration components",
      "Post\u2011test examination reveals corrosion"
    ],
    "recommended_actions": [
      "Replace affected bearing or gear component",
      "Improve surface finish and apply anti\u2011corrosion treatments",
      "Increase monitoring of high\u2011frequency envelope signals"
    ]
  },
  "polishing_wear": {
    "name": "Polishing Wear",
    "description": "An extremely mild form of abrasive wear that results in a highly polished, sometimes reflective surface.",
    "symptoms": [],
    "recommended_actions": []
  },
  "FM_BEARING_INNER_RACE": {
    "name": "Inner Race Bearing Damage",
    "description": "Damage to the inner race of a rolling element bearing, typically indicated by characteristic fault frequencies (BPFI).",
    "symptoms": [
      "Presence of BPFI peaks in envelope spectrum",
      "Increased vibration amplitude at fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling or wear",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_BEARING_OUTER_RACE": {
    "name": "Outer Race Bearing Damage",
    "description": "Damage to the outer race of a rolling element bearing, typically indicated by BPFO peaks in envelope analysis.",
    "symptoms": [
      "Presence of BPFO peaks in envelope spectrum",
      "Elevated vibration at outer\u2011race fault frequency"
    ],
    "recommended_actions": [
      "Inspect bearing for spalling on outer race",
      "Replace bearing if damage is confirmed"
    ]
  },
  "FM_GEAR_SCUFFING": {
    "name": "Gear Scuffing",
    "description": "Surface damage on gear teeth caused by abrasive wear, often observed as high sideband energy and large kurtosis in modulation signals.",
    "symptoms": [
      "High sideband energy around gear mesh frequency",
      "Large kurtosis values in amplitude/phase modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear teeth for scuff marks",
      "Consider gear replacement or re\u2011grinding"
    ]
  },
  "FM_GEAR_FRETTING_CORROSION": {
    "name": "Gear Fretting Corrosion",
    "description": "Localized surface damage due to repeated micro\u2011slip and corrosion, leading to increased vibration sidebands.",
    "symptoms": [
      "Moderate sideband levels",
      "Elevated kurtosis in modulation signals"
    ],
    "recommended_actions": [
      "Inspect gear for fretting pits and corrosion",
      "Apply protective coating or replace gear if severe"
    ]
  },
  "FM_HS_Gear_Scuffing": {
    "name": "High\u2011Speed Gear Set Scuffing",
    "description": "Severe scuffing observed on the high\u2011speed pinion gear set, identified by increased sideband energy and visual inspection.",
    "symptoms": [
      "High sideband energy ratio (31.4\u202f% vs 223.5\u202f% healthy)"
    ],
    "recommended_actions": [
      "Inspect gear teeth, replace or re\u2011machine the high\u2011speed gear set."
    ]
  },
  "FM_INT_Gear_FrettingCorrosion": {
    "name": "Intermediate Gear Set Fretting Corrosion and Scuffing",
    "description": "Severe fretting corrosion and scuffing on
```

## File: `sources_bibliography.json`

_The source document states the overall gear ratio of 1:81.49 (L78‑L79), describes a low‑speed planetary stage plus two parallel stages (L95‑L98), lists the 125+ sensors with specific accelerometer locations (L261‑L268), details bearing types and part numbers (L155‑L184), and provides a table of actual gearbox damage detectable by vibration analysis (L298‑L310). These excerpts supply the geometry, sensor mapping, bearing catalog, and damage history needed for the updates._

### merge `sources` (+ ['Vibration_Condition_Monitoring_Benchmarking_Datasets_2023'])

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
    "title": "Wind Turbine Gearbox Condition Monitoring Round Robin Study",
    "authors": [
      "NREL Round Robin Team"
    ],
    "year": 2012,
    "type": "report",
    "url": "NREL/TP-5000-52748",
    "notes": "Contains sensor\u2011component mapping, fault detection results and discussion of planetary gear fault patterns."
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
    "notes": "NREL/SR-5000-53062, February 2012"
  },
  "NREL_55207_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "W. LaCava",
      "H. Link",
      "B. McNiff"
    ],
    "year": 2012,
    "type": "report",
    "url": "http://www.osti.gov/bridge",
    "notes": "Preprint presented at the 2012 Leuven Conference on Noise and Vibration Engineering (NREL/CP-5000-55207)."
  },
  "bearing_damage_and_failure_analysis_2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Glossary of bearing damage types, pages 102\u2011104."
  },
  "envelope_analysis_2026": {
    "title": "Envelope analysis - the key to rolling-element bearing diagnosis",
    "authors": [
      "Jude C. Urrech",
      "Mark Gaudel"
    ],
    "year": 2026,
    "type": "report",
    "notes": "PDF source document providing bearing characteristic frequencies and envelope analysis methodology."
  },
  "gridfm_2026": {
    "title": "GridFM Prediction mechanism for WT",
    "authors": [
      "A. S.",
      "M. A. M.",
      "S. B.",
      "A. H.",
      "M. A."
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Multi\u2011task learning framework for load, price, emission and renewable generation forecasting; published in Energies 2026, 19, 357."
  },
  "ISO-20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016",
    "notes": "Standard provides general guidelines for vibration measurement and evaluation on rotating and non\u2011rotating parts of machines."
  },
  "ISO-20816-2-2017": {
    "title": "ISO 20816-2:2017 Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Industrial machines",
    "authors": [],
    "year": 2017,
    "type": "standard",
    "url": "",
    "notes": "Primary source for vibration displacement vs. speed relationships and bearing clearance guidance."
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Evaluation of machine vibration \u2014 Part 3: Wind turbines with gearboxes",
    "authors": [
      "ISO"
    ],
    "year": 2022,
    "type": "standard",
    "notes": "Describes the use of vibration velocity as a frequency\u2011independent evaluation parameter for 10\u202fHz\u20131000\u202fHz, and states that acceleration\u2011based criteria are required for bearing\u2011related and gear\u2011mesh vibration components."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Guidelines for the application of ISO 10816 to wind turbines",
    "authors
```

## File: `component_registry.json`

_The source document states the overall gear ratio of 1:81.49 (L78‑L79), describes a low‑speed planetary stage plus two parallel stages (L95‑L98), lists the 125+ sensors with specific accelerometer locations (L261‑L268), details bearing types and part numbers (L155‑L184), and provides a table of actual gearbox damage detectable by vibration analysis (L298‑L310). These excerpts supply the geometry, sensor mapping, bearing catalog, and damage history needed for the updates._

### merge `stages` (+ ['planetary_stage', 'intermediate_stage', 'high_speed_stage', 'low_speed_shaft'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "stage_ls": {
    "name": "Low speed planetary stage",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ]
  },
  "stage_ims": {
    "name": "Intermediate speed stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "stage_hss": {
    "name": "High speed stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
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
  "high_speed_stage": {
    "name": "High Speed Stage",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  },
  "intermediate_stage": {
    "name": "Intermediate Speed Stage",
    "sensors_primary": [
      "AN6"
    ]
  },
  "low_speed_stage": {
    "name": "Low\u2011speed stage (LS)",
    "sensors_primary": []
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
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "Carrier downwind bearing"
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
    "component_id": "HSS_pinion",
    "verified_failures": [
      "Gear tooth failure"
    ]
  },
  "damage_2": {
    "component_id": "HSS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_3": {
    "component_id": "ISS_gear",
    "verified_failures": [
      "Early gear failure"
    ]
  },
  "damage_4": {
    "component_id": "ISS_upwind_bearing",
    "verified_failures": [
      "Inner race fault"
    ]
  },
  "damage_5": {
    "component_id": "ISS_downwind_bearing",
    "verified_failures": [
      "Outer race fault"
    ]
  },
  "damage_6": {
    "component_id": "intermediate_shaft_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_7": {
    "component_id": "high_speed_shaft_downwind_bearing",
    "verified_failures": [
      "FM_BEARING_INNER_RACE"
    ]
  },
  "damage_8": {
    "component_id": "planet_carrier_upwind_bearing",
    "verified_failures": [
      "FM_BEARING_OUTER_RACE"
    ]
  }
}
```

## File: `sensor_locations.json`

_The source document states the overall gear ratio of 1:81.49 (L78‑L79), describes a low‑speed planetary stage plus two parallel stages (L95‑L98), lists the 125+ sensors with specific accelerometer locations (L261‑L268), details bearing types and part numbers (L155‑L184), and provides a table of actual gearbox damage detectable by vibration analysis (L298‑L310). These excerpts supply the geometry, sensor mapping, bearing catalog, and damage history needed for the updates._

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
  "AN5": {
    "location": "Low\u2011Speed Shaft",
    "monitoring_region": "Low\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN6": {
    "location": "Intermediate\u2011Speed Shaft",
    "monitoring_region": "Intermediate\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN7": {
    "location": "High\u2011Speed Shaft",
    "monitoring_region": "High\u2011Speed Shaft",
    "direction": "radial"
  },
  "AN8": {
    "location": "HS\u2011SH upwind bearing",
    "monitoring_region": "High\u2011Speed Shaft upwind bearing",
    "direction": "radial"
  },
  "AN9": {
    "location": "HS\u2011SH downwind bearing",
    "monitoring_region": "High\u2011Speed Shaft downwind bearing",
    "direction": "radial"
  },
  "AN10": {
    "location": "Carrier downwind bearing",
    "monitoring_region": "Planet carrier downwind bearing",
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
  "stage_ls": [
    "AN3",
    "AN4",
    "AN5",
    "AN10"
  ],
  "stage_ims": [
    "AN6"
  ],
  "stage_hss": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "planetary_stage": [
    "AN3",
    "AN4",
    "AN10"
  ],
  "high_speed_stage": [
    "AN7",
    "AN8",
    "AN9"
  ],
  "intermediate_stage": [
    "AN6"
  ],
  "low_speed_stage": [
    "AN5"
  ],
  "bearing_H_stage": [
    "AN3"
  ],
  "bearing_D_stage": [
    "AN6"
  ],
  "low_speed_shaft": [
    "AN5"
  ]
}
```

## File: `bearing_catalog.json`

_The source document states the overall gear ratio of 1:81.49 (L78‑L79), describes a low‑speed planetary stage plus two parallel stages (L95‑L98), lists the 125+ sensors with specific accelerometer locations (L261‑L268), details bearing types and part numbers (L155‑L184), and provides a table of actual gearbox damage detectable by vibration analysis (L298‑L310). These excerpts supply the geometry, sensor mapping, bearing catalog, and damage history needed for the updates._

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
  },
  "HS_Bearing_1": {
    "type": "roller bearing",
    "monitored_by_sensors": [
      "AN9"
    ]
  }
}
```

## File: `gearbox_damage_history.json`

_The source document states the overall gear ratio of 1:81.49 (L78‑L79), describes a low‑speed planetary stage plus two parallel stages (L95‑L98), lists the 125+ sensors with specific accelerometer locations (L261‑L268), details bearing types and part numbers (L155‑L184), and provides a table of actual gearbox damage detectable by vibration analysis (L298‑L310). These excerpts supply the geometry, sensor mapping, bearing catalog, and damage history needed for the updates._

### merge `damage_assessment` (+ ['damage_1', 'damage_2', 'damage_3', 'damage_4', 'damage_5', 'damage_6', 'damage_7'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "damage_1": {
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 31.4\u202f% (healthy) vs 223.5\u202f% (faulty)."
  },
  "damage_2": {
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 107.7\u202f%."
  },
  "damage_3": {
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "severity": "Moderate",
    "rationale": "Sideband energy ratio increased to 43.7\u202f%."
  },
  "damage_4": {
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "severity": "Severe",
    "rationale": "Sideband energy ratio increased to 237.5\u202f%."
  },
  "damage_5": {
    "component": "IMS\u2011SH downwind bearings",
    "failure_modes": [
      "Assembly damage",
      "Dents"
    ],
    "severity": "Severe",
    "rationale": "Wavelet envelope peak at BPFI on sensor AN3."
  },
  "damage_6": {
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "Scuffing and polishing",
      "Fretting corrosion"
    ],
    "severity": "Moderate",
    "rationale": "Wavelet envelope peak at BPFI on sensor AN6."
  },
  "damage_7": {
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "Fretting corrosion"
    ],
    "severity": "Severe",
    "rationale": "Not identified by vibration analysis."
  },
  "damage_8": {
    "component": "Bearing A1",
    "failure_modes": [
      "Overheating"
    ],
    "severity": "Severe",
    "rationale": "Not identified by vibration analysis."
  }
}
```

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "comp_hss_gear",
    "failure_modes": [
      "fm_scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "bearing_HSS_downwind",
    "failure_modes": [
      "fm_overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "stage_ims",
    "failure_modes": [
      "fm_fretting_corrosion"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 1,
    "component": "high_speed_shaft_pinion",
    "failure_modes": [
      "FM_GEAR_SCUFFING"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "intermediate_speed_shaft_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "high_speed_shaft_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "ring_gear",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "sun_pinion",
    "failure_modes": [
      "FM_GEAR_SCUFFING",
      "FM_GEAR_FRETTING_CORROSION"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 6,
    "component": "intermediate_shaft_upwind_bearing",
    "failure_modes": [
      "FM_BEARING_INNER_RACE"
    ],
    "damage_location_id": "damage_6"
  },
  {
    "damage_number": 7,
    "component": "high_speed_shaft_downwind_bearing",
    "failure_modes": [
      "FM_BEARING_INNER_RACE"
    ],
    "damage_location_id": "damage_7"
  },
  {
    "damage_number": 8,
    "component": "planet_carrier_upwind_bearing",
    "failure_modes": [
      "FM_BEARING_OUTER_RACE"
    ],
    "damage_location_id": "damage_8"
  },
  {
    "damage_number": 1,
    "component": "HS\u2011ST gear set",
    "failure_modes": [
      "Scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HS\u2011SH downwind bearings",
    "failure_modes": [
      "Overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "IMS\u2011ST gear set",
    "failure_modes": [
      "Fretting corrosion",
      "Scuffing",
      "Polishing wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "IMS\u2011SH upwind bearing",
    "failure_modes": [
      "Assembly damage",
      "Scuffing",
      "Dents"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "IMS\u2011SH downwind bearings",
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

## Publish

```bash
py -m src.gearbox_analyst knowledge publish --proposal 2026-06-23T11-19-04
```
