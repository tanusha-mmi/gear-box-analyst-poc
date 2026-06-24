# Knowledge compile proposal — review

**Proposal ID:** `2026-06-19T09-19-07`
**Created:** 2026-06-19T09:19:07.463003+00:00

## Source documents

- `bearing damage and failure analysis.pdf` (hash `f9474ccf…`)
- `envelope analysis.pdf` (hash `36f6f86b…`)
- `GridFM Prediction mechanism for WT.pdf` (hash `a0a12baa…`)
- `ISO-20816-1-2016.pdf` (hash `bc71abc7…`)
- `ISO-20816-2-2017.pdf` (hash `a39fa16d…`)
- `ISO-20816-3-2022.pdf` (hash `8558fe96…`)
- `ISO-20816-4-2018.pdf` (hash `14aec729…`)
- `ISO-20816-5-2018.pdf` (hash `d4056b12…`)
- `ISO-20816-8-2018.pdf` (hash `a976e218…`)
- `ISO-20816-9-2020.pdf` (hash `4b4c637f…`)
- `Oil & Vibration Condition Monitoring for Wind Turbines.pdf` (hash `719bccf1…`)
- `order tracking.pdf` (hash `e87ec399…`)
- `pdfcoffee.com_vibration-analysis-cat-1-pdf-free.pdf` (hash `b1ba19f8…`)
- `Physics_Energy_Based_General_Purpose_Transformers.pdf` (hash `b5cef8ae…`)
- `SpectralKurtosisTheoryAReviewthroughSimulations--GJRE-Vol.XV-Issue.6.pdf` (hash `e785b1f9…`)
- `toaz.info-vibration-analysis-pr_debb469dc6c2491c554d4c9c72b86176.pdf` (hash `32874588…`)
- `Vibration Condition Monitoring Benchmarking Datasets (1).pdf` (hash `187b2acd…`)
- `Vibration.pdf` (hash `4df57f4e…`)
- `wind-capabilites-technology-innovation.pdf` (hash `8160a189…`)

## Errors

- ISO-20816-5-2018.pdf (8/19): Stream has ended unexpectedly
- ISO-20816-8-2018.pdf (9/19): Stream has ended unexpectedly
- pdfcoffee.com_vibration-analysis-cat-1-pdf-free.pdf (13/19): cryptography>=3.1 is required for AES algorithm

## Proposed changes

## File: `knowledge_graph.json`

_The PDF provides explicit descriptions of bearing failure modes, the symptoms they produce (temperature rise, vibration, noise, lubrication issues) and the components involved (seal, lubricant, shaft, housing). These statements are directly extracted with line citations and encoded as nodes and edges. Reasoning chains formalise the diagnostic logic linking observed metrics to underlying failure modes, enabling a knowledge graph that can be queried for gearbox diagnostic purposes._

## File: `reasoning.json`

_The PDF provides explicit descriptions of bearing failure modes, the symptoms they produce (temperature rise, vibration, noise, lubrication issues) and the components involved (seal, lubricant, shaft, housing). These statements are directly extracted with line citations and encoded as nodes and edges. Reasoning chains formalise the diagnostic logic linking observed metrics to underlying failure modes, enabling a knowledge graph that can be queried for gearbox diagnostic purposes._

### merge `chains` (+ ['rule1', 'rule2', 'rule3', 'rule4', 'rule5'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The PDF provides explicit descriptions of bearing failure modes, the symptoms they produce (temperature rise, vibration, noise, lubrication issues) and the components involved (seal, lubricant, shaft, housing). These statements are directly extracted with line citations and encoded as nodes and edges. Reasoning chains formalise the diagnostic logic linking observed metrics to underlying failure modes, enabling a knowledge graph that can be queried for gearbox diagnostic purposes._

### merge `sources` (+ ['src1'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The document describes lock‑nut looseness causing inner‑ring creep, increased noise and heat (L1363‑L1370), false brinelling from vibration while stationary (L1430‑L1436), electrical erosion mechanisms and symptoms (L1840‑L1842, L2740‑L2745), overload deformation and handling damage (L2848‑L2858), and particle‑induced indentations leading to spalling (L2910‑L2928). These passages support the added failure‑mode definitions, the hypothesis rule for a loose lock nut, and the associated reasoning steps._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_The document describes lock‑nut looseness causing inner‑ring creep, increased noise and heat (L1363‑L1370), false brinelling from vibration while stationary (L1430‑L1436), electrical erosion mechanisms and symptoms (L1840‑L1842, L2740‑L2745), overload deformation and handling damage (L2848‑L2858), and particle‑induced indentations leading to spalling (L2910‑L2928). These passages support the added failure‑mode definitions, the hypothesis rule for a loose lock nut, and the associated reasoning steps._

### merge `failure_modes` (+ ['FM_CREEP', 'FM_FALSE_BRINELLING', 'FM_ELECTRICAL_EROSION', 'FM_OVERLOAD_DEFORMATION', 'FM_INDENTATIONS_FROM_PARTICLES'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `reasoning.json`

_The document describes lock‑nut looseness causing inner‑ring creep, increased noise and heat (L1363‑L1370), false brinelling from vibration while stationary (L1430‑L1436), electrical erosion mechanisms and symptoms (L1840‑L1842, L2740‑L2745), overload deformation and handling damage (L2848‑L2858), and particle‑induced indentations leading to spalling (L2910‑L2928). These passages support the added failure‑mode definitions, the hypothesis rule for a loose lock nut, and the associated reasoning steps._

### merge `chains` (+ ['R_LOCK_NUT_LOOSE'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The source document describes indentations from particles (L3390‑L3395), current leakage erosion with micro‑craters (L3727‑L3730), and false brinelling characteristics (L3289‑L3295). These sections provide concrete symptoms, causes, and corrective actions that justify the added failure modes and hypothesis rules, with sensor‑specific frequency bands referenced from the envelope bands definitions (planetary defects 8‑18 kHz, HSS bearing defects 4‑10.5 kHz, LS bearing defects 500‑5 kHz)._

### merge `sources` (+ ['BDFA_2024'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The source document describes indentations from particles (L3390‑L3395), current leakage erosion with micro‑craters (L3727‑L3730), and false brinelling characteristics (L3289‑L3295). These sections provide concrete symptoms, causes, and corrective actions that justify the added failure modes and hypothesis rules, with sensor‑specific frequency bands referenced from the envelope bands definitions (planetary defects 8‑18 kHz, HSS bearing defects 4‑10.5 kHz, LS bearing defects 500‑5 kHz)._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_The source document describes indentations from particles (L3390‑L3395), current leakage erosion with micro‑craters (L3727‑L3730), and false brinelling characteristics (L3289‑L3295). These sections provide concrete symptoms, causes, and corrective actions that justify the added failure modes and hypothesis rules, with sensor‑specific frequency bands referenced from the envelope bands definitions (planetary defects 8‑18 kHz, HSS bearing defects 4‑10.5 kHz, LS bearing defects 500‑5 kHz)._

### merge `failure_modes` (+ ['FM_indentations_particles', 'FM_current_leakage_erosion', 'FM_false_brinnelling'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `sources_bibliography.json`

_The glossary section of the source PDF (lines L4633‑L4636, L4640‑L4646, L4647‑L4652, L4655‑L4658, L4659‑L4663, L4666‑L4675, L4669‑L4670, L4681‑L4685, L4686‑L4692, L4694‑L4699, L4712‑L4715, L4716‑L4720, L4721‑L4728, L4729‑L4734, L4735‑L4739, L4740‑L4744, L4745‑L4749, L4750‑L4755, L4757‑L4760, L4764‑L4771, L4772‑L4775, L4776‑L4784, L4785‑L4791, L4792‑L4795, L4796‑L4800, L4801‑L4808, L4814‑L4819, L4821‑L4828) provide concise definitions of bearing failure modes. These definitions were added as new failure mode entries, linked to the source in the knowledge graph, and a reasoning snippet was created for Peeling, all directly supported by the cited lines._

### merge `sources` (+ ['BDFA2025'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `gear_failures.json`

_The glossary section of the source PDF (lines L4633‑L4636, L4640‑L4646, L4647‑L4652, L4655‑L4658, L4659‑L4663, L4666‑L4675, L4669‑L4670, L4681‑L4685, L4686‑L4692, L4694‑L4699, L4712‑L4715, L4716‑L4720, L4721‑L4728, L4729‑L4734, L4735‑L4739, L4740‑L4744, L4745‑L4749, L4750‑L4755, L4757‑L4760, L4764‑L4771, L4772‑L4775, L4776‑L4784, L4785‑L4791, L4792‑L4795, L4796‑L4800, L4801‑L4808, L4814‑L4819, L4821‑L4828) provide concise definitions of bearing failure modes. These definitions were added as new failure mode entries, linked to the source in the knowledge graph, and a reasoning snippet was created for Peeling, all directly supported by the cited lines._

### merge `failure_modes` (+ ['FM_peeling', 'FM_pitting', 'FM_plastic_deformation_overload', 'FM_polishing_wear', 'FM_premature_fatigue', 'FM_primary_iso_failure_mode', 'FM_rehardening', 'FM_residual_stress', 'FM_rolling_element_spacing', 'FM_rolling_contact_fatigue', 'FM_running_in', 'FM_rust', 'FM_scoring', 'FM_scratching', 'FM_scuffing', 'FM_seizing', 'FM_skidding', 'FM_smearing', 'FM_smoothing', 'FM_spalling', 'FM_surface_distress', 'FM_surface_initiated_fatigue', 'FM_thermal_cracking', 'FM_true_brinelling', 'FM_transition_fit', 'FM_washboarding', 'FM_wear', 'FM_white_etching_cracks'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_The glossary section of the source PDF (lines L4633‑L4636, L4640‑L4646, L4647‑L4652, L4655‑L4658, L4659‑L4663, L4666‑L4675, L4669‑L4670, L4681‑L4685, L4686‑L4692, L4694‑L4699, L4712‑L4715, L4716‑L4720, L4721‑L4728, L4729‑L4734, L4735‑L4739, L4740‑L4744, L4745‑L4749, L4750‑L4755, L4757‑L4760, L4764‑L4771, L4772‑L4775, L4776‑L4784, L4785‑L4791, L4792‑L4795, L4796‑L4800, L4801‑L4808, L4814‑L4819, L4821‑L4828) provide concise definitions of bearing failure modes. These definitions were added as new failure mode entries, linked to the source in the knowledge graph, and a reasoning snippet was created for Peeling, all directly supported by the cited lines._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_The glossary section of the source PDF (lines L4633‑L4636, L4640‑L4646, L4647‑L4652, L4655‑L4658, L4659‑L4663, L4666‑L4675, L4669‑L4670, L4681‑L4685, L4686‑L4692, L4694‑L4699, L4712‑L4715, L4716‑L4720, L4721‑L4728, L4729‑L4734, L4735‑L4739, L4740‑L4744, L4745‑L4749, L4750‑L4755, L4757‑L4760, L4764‑L4771, L4772‑L4775, L4776‑L4784, L4785‑L4791, L4792‑L4795, L4796‑L4800, L4801‑L4808, L4814‑L4819, L4821‑L4828) provide concise definitions of bearing failure modes. These definitions were added as new failure mode entries, linked to the source in the knowledge graph, and a reasoning snippet was created for Peeling, all directly supported by the cited lines._

### merge `chains` (+ ['def_peeling'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `gear_failures.json`

_The case study describes three transverse cracks on the inner race producing a three‑peak pattern in the envelope spectrum, each peak equal to the ball‑pass frequency (BPFI) (L270‑274). Earlier sections note that envelope analysis reveals peaks at the bearing fault impact rate, such as BPFI, and that the first sign of bearing degradation is an increase in amplitude in the 5 kHz–20 kHz region (L120‑124, L262‑264)._

### merge `failure_modes` (+ ['inner_race_crack'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `sources_bibliography.json`

_The source document (L3‑L10) presents a new forecasting model (GridFM) for power‑grid variables and does not contain any information relevant to gearbox vibration, sensor patterns, or failure modes. Therefore, the only factual update applicable to the knowledge base is the addition of this source to the bibliography._

### merge `sources` (+ ['GridFM2026'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `sources_bibliography.json`

_The document details the GridFM multi‑task learning framework (L1193‑L1199) and reports its forecasting performance improvements (L1203‑L1208). The DOI for the paper is provided (L1209, L1260, L1317). These facts justify adding a new journal bibliography entry._

### merge `sources` (+ ['gridfm2026'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `sources_bibliography.json`

_The ISO 20816-1:2016 standard (L314‑L316) identifies peak‑to‑peak displacement as the preferred shaft vibration quantity and (L288‑L295) describes how absolute shaft vibration is measured, providing factual basis for a hypothesis rule linking excessive peak‑to‑peak displacement on high‑speed shaft sensors (AN7, AN8) to a shaft vibration failure mode._

### merge `sources` (+ ['ISO20816-1-2016'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The ISO 20816-1:2016 standard (L314‑L316) identifies peak‑to‑peak displacement as the preferred shaft vibration quantity and (L288‑L295) describes how absolute shaft vibration is measured, providing factual basis for a hypothesis rule linking excessive peak‑to‑peak displacement on high‑speed shaft sensors (AN7, AN8) to a shaft vibration failure mode._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `reasoning.json`

_The ISO 20816-1:2016 standard (L314‑L316) identifies peak‑to‑peak displacement as the preferred shaft vibration quantity and (L288‑L295) describes how absolute shaft vibration is measured, providing factual basis for a hypothesis rule linking excessive peak‑to‑peak displacement on high‑speed shaft sensors (AN7, AN8) to a shaft vibration failure mode._

### merge `chains` (+ ['ISO20816_shaft_pp_disp'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The ISO 20816‑2:2017 standard defines measurement locations for radial vibration on bearing housings (L149‑L152) and establishes evaluation zones (L405‑L410). It also provides guidance on alarm limits relative to the B/C boundary (L522‑L525). These facts support adding a bibliography entry for the standard, a failure mode for excessive bearing housing vibration, and a hypothesis rule that flags this condition when sensors AN3/AN4 record rms values above the Zone B/C boundary._

### merge `sources` (+ ['ISO20816-2-2017'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The ISO 20816‑2:2017 standard defines measurement locations for radial vibration on bearing housings (L149‑L152) and establishes evaluation zones (L405‑L410). It also provides guidance on alarm limits relative to the B/C boundary (L522‑L525). These facts support adding a bibliography entry for the standard, a failure mode for excessive bearing housing vibration, and a hypothesis rule that flags this condition when sensors AN3/AN4 record rms values above the Zone B/C boundary._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_The ISO 20816‑2:2017 standard defines measurement locations for radial vibration on bearing housings (L149‑L152) and establishes evaluation zones (L405‑L410). It also provides guidance on alarm limits relative to the B/C boundary (L522‑L525). These facts support adding a bibliography entry for the standard, a failure mode for excessive bearing housing vibration, and a hypothesis rule that flags this condition when sensors AN3/AN4 record rms values above the Zone B/C boundary._

### merge `failure_modes` (+ ['excessive_bearing_housing_vibration'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `reasoning.json`

_The ISO 20816‑2:2017 standard defines measurement locations for radial vibration on bearing housings (L149‑L152) and establishes evaluation zones (L405‑L410). It also provides guidance on alarm limits relative to the B/C boundary (L522‑L525). These facts support adding a bibliography entry for the standard, a failure mode for excessive bearing housing vibration, and a hypothesis rule that flags this condition when sensors AN3/AN4 record rms values above the Zone B/C boundary._

### merge `chains` (+ ['ISO20816-2-2017_rule_1'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_ISO 20816‑2:2017 explains that at low shaft speeds a constant vibration velocity results in increasing displacement (L894‑L902) and that bearing clearance dictates reduced evaluation‑zone limits for shaft relative vibration (L932‑L940). These facts justify adding a rule that flags excess bearing housing displacement when low‑speed displacement exceeds the clearance‑based threshold, and they also support raising the weight of the ‘baseline_exceeded’ evidence because displacement baseline violations are now recognised as a critical indicator._

### merge `sources` (+ ['ISO20816-2-2017'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_ISO 20816‑2:2017 explains that at low shaft speeds a constant vibration velocity results in increasing displacement (L894‑L902) and that bearing clearance dictates reduced evaluation‑zone limits for shaft relative vibration (L932‑L940). These facts justify adding a rule that flags excess bearing housing displacement when low‑speed displacement exceeds the clearance‑based threshold, and they also support raising the weight of the ‘baseline_exceeded’ evidence because displacement baseline violations are now recognised as a critical indicator._

### merge `evidence_weights` (+ ['baseline_exceeded'])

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
  "baseline_exceeded": 0.5,
  "teardown_correlation": 0.2,
  "envelope_bearing_peak": 0.7,
  "ser_above_threshold": 0.8
}
```

## File: `hypothesis_rules.json`

_ISO 20816‑2:2017 explains that at low shaft speeds a constant vibration velocity results in increasing displacement (L894‑L902) and that bearing clearance dictates reduced evaluation‑zone limits for shaft relative vibration (L932‑L940). These facts justify adding a rule that flags excess bearing housing displacement when low‑speed displacement exceeds the clearance‑based threshold, and they also support raising the weight of the ‘baseline_exceeded’ evidence because displacement baseline violations are now recognised as a critical indicator._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_ISO 20816‑2:2017 explains that at low shaft speeds a constant vibration velocity results in increasing displacement (L894‑L902) and that bearing clearance dictates reduced evaluation‑zone limits for shaft relative vibration (L932‑L940). These facts justify adding a rule that flags excess bearing housing displacement when low‑speed displacement exceeds the clearance‑based threshold, and they also support raising the weight of the ‘baseline_exceeded’ evidence because displacement baseline violations are now recognised as a critical indicator._

### merge `failure_modes` (+ ['bearing_housing_displacement_excess'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_ISO 20816‑2:2017 explains that at low shaft speeds a constant vibration velocity results in increasing displacement (L894‑L902) and that bearing clearance dictates reduced evaluation‑zone limits for shaft relative vibration (L932‑L940). These facts justify adding a rule that flags excess bearing housing displacement when low‑speed displacement exceeds the clearance‑based threshold, and they also support raising the weight of the ‘baseline_exceeded’ evidence because displacement baseline violations are now recognised as a critical indicator._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_ISO 20816‑2:2017 explains that at low shaft speeds a constant vibration velocity results in increasing displacement (L894‑L902) and that bearing clearance dictates reduced evaluation‑zone limits for shaft relative vibration (L932‑L940). These facts justify adding a rule that flags excess bearing housing displacement when low‑speed displacement exceeds the clearance‑based threshold, and they also support raising the weight of the ‘baseline_exceeded’ evidence because displacement baseline violations are now recognised as a critical indicator._

### merge `chains` (+ ['R_low_speed_displacement'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_ISO 20816‑3:2022 explicitly states that a change in vibration magnitude exceeding 25 % of the Zone B/C boundary is significant and should trigger diagnostic investigations (see lines L555‑L558). This factual clause supports adding a high‑confidence hypothesis rule that maps such a change to an "Incipient Damage" failure mode for gearboxes._

### merge `sources` (+ ['ISO20816-3-2022'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_ISO 20816‑3:2022 explicitly states that a change in vibration magnitude exceeding 25 % of the Zone B/C boundary is significant and should trigger diagnostic investigations (see lines L555‑L558). This factual clause supports adding a high‑confidence hypothesis rule that maps such a change to an "Incipient Damage" failure mode for gearboxes._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_ISO 20816‑3:2022 explicitly states that a change in vibration magnitude exceeding 25 % of the Zone B/C boundary is significant and should trigger diagnostic investigations (see lines L555‑L558). This factual clause supports adding a high‑confidence hypothesis rule that maps such a change to an "Incipient Damage" failure mode for gearboxes._

### merge `failure_modes` (+ ['incipient_damage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_ISO 20816‑3:2022 explicitly states that a change in vibration magnitude exceeding 25 % of the Zone B/C boundary is significant and should trigger diagnostic investigations (see lines L555‑L558). This factual clause supports adding a high‑confidence hypothesis rule that maps such a change to an "Incipient Damage" failure mode for gearboxes._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_ISO 20816‑3:2022 explicitly states that a change in vibration magnitude exceeding 25 % of the Zone B/C boundary is significant and should trigger diagnostic investigations (see lines L555‑L558). This factual clause supports adding a high‑confidence hypothesis rule that maps such a change to an "Incipient Damage" failure mode for gearboxes._

### merge `chains` (+ ['ISO20816-3-2022_rule_25pct_change'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_ISO 20816‑3 explicitly states that at low frequencies displacement increases rapidly and can be of concern for bearing housing and ancillary equipment (L944‑L953), justifying a hypothesis rule linking low‑speed RMS displacement from sensor AN5 to a Low Speed Displacement Concern failure mode._

### merge `sources` (+ ['ISO20816-3', 'Rathbone1939'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_ISO 20816‑3 explicitly states that at low frequencies displacement increases rapidly and can be of concern for bearing housing and ancillary equipment (L944‑L953), justifying a hypothesis rule linking low‑speed RMS displacement from sensor AN5 to a Low Speed Displacement Concern failure mode._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_ISO 20816‑3 explicitly states that at low frequencies displacement increases rapidly and can be of concern for bearing housing and ancillary equipment (L944‑L953), justifying a hypothesis rule linking low‑speed RMS displacement from sensor AN5 to a Low Speed Displacement Concern failure mode._

### merge `failure_modes` (+ ['FM_LOW_SPEED_DISP'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_ISO 20816‑3 explicitly states that at low frequencies displacement increases rapidly and can be of concern for bearing housing and ancillary equipment (L944‑L953), justifying a hypothesis rule linking low‑speed RMS displacement from sensor AN5 to a Low Speed Displacement Concern failure mode._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_ISO 20816‑3 explicitly states that at low frequencies displacement increases rapidly and can be of concern for bearing housing and ancillary equipment (L944‑L953), justifying a hypothesis rule linking low‑speed RMS displacement from sensor AN5 to a Low Speed Displacement Concern failure mode._

### merge `chains` (+ ['HR_LOW_SPEED_DISP'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_ISO 20816‑4 defines four evaluation zones (A‑D) for vibration magnitude of non‑rotating parts (L377‑L384). It specifies that the ALARM limit is baseline + 25 % of the zone B/C boundary and must not exceed 1.25 × that boundary (L482‑L485). The TRIP limit may be up to 25 × the zone C/D boundary (L511‑L513). These definitions provide a clear quantitative trigger for the ‘Excessive Vibration’ failure mode, allowing the hypothesis rule to be added with high confidence. Additional sections describe measurement frequency range (10 Hz to three times the maximum operating frequency, L232‑L236), sensor placement (two orthogonal radial transducers per bearing, vertical/horizontal preferred, L241‑L247), and the relationship between peak and RMS values (peak ≈ √2 × RMS for single‑frequency signals, L454‑L462), all of which support the evidence pattern for the rule._

### merge `sources` (+ ['ISO20816-4-2018'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_ISO 20816‑4 defines four evaluation zones (A‑D) for vibration magnitude of non‑rotating parts (L377‑L384). It specifies that the ALARM limit is baseline + 25 % of the zone B/C boundary and must not exceed 1.25 × that boundary (L482‑L485). The TRIP limit may be up to 25 × the zone C/D boundary (L511‑L513). These definitions provide a clear quantitative trigger for the ‘Excessive Vibration’ failure mode, allowing the hypothesis rule to be added with high confidence. Additional sections describe measurement frequency range (10 Hz to three times the maximum operating frequency, L232‑L236), sensor placement (two orthogonal radial transducers per bearing, vertical/horizontal preferred, L241‑L247), and the relationship between peak and RMS values (peak ≈ √2 × RMS for single‑frequency signals, L454‑L462), all of which support the evidence pattern for the rule._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_ISO 20816‑4 defines four evaluation zones (A‑D) for vibration magnitude of non‑rotating parts (L377‑L384). It specifies that the ALARM limit is baseline + 25 % of the zone B/C boundary and must not exceed 1.25 × that boundary (L482‑L485). The TRIP limit may be up to 25 × the zone C/D boundary (L511‑L513). These definitions provide a clear quantitative trigger for the ‘Excessive Vibration’ failure mode, allowing the hypothesis rule to be added with high confidence. Additional sections describe measurement frequency range (10 Hz to three times the maximum operating frequency, L232‑L236), sensor placement (two orthogonal radial transducers per bearing, vertical/horizontal preferred, L241‑L247), and the relationship between peak and RMS values (peak ≈ √2 × RMS for single‑frequency signals, L454‑L462), all of which support the evidence pattern for the rule._

### merge `failure_modes` (+ ['excessive_vibration'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_ISO 20816‑4 defines four evaluation zones (A‑D) for vibration magnitude of non‑rotating parts (L377‑L384). It specifies that the ALARM limit is baseline + 25 % of the zone B/C boundary and must not exceed 1.25 × that boundary (L482‑L485). The TRIP limit may be up to 25 × the zone C/D boundary (L511‑L513). These definitions provide a clear quantitative trigger for the ‘Excessive Vibration’ failure mode, allowing the hypothesis rule to be added with high confidence. Additional sections describe measurement frequency range (10 Hz to three times the maximum operating frequency, L232‑L236), sensor placement (two orthogonal radial transducers per bearing, vertical/horizontal preferred, L241‑L247), and the relationship between peak and RMS values (peak ≈ √2 × RMS for single‑frequency signals, L454‑L462), all of which support the evidence pattern for the rule._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_ISO 20816‑4 defines four evaluation zones (A‑D) for vibration magnitude of non‑rotating parts (L377‑L384). It specifies that the ALARM limit is baseline + 25 % of the zone B/C boundary and must not exceed 1.25 × that boundary (L482‑L485). The TRIP limit may be up to 25 × the zone C/D boundary (L511‑L513). These definitions provide a clear quantitative trigger for the ‘Excessive Vibration’ failure mode, allowing the hypothesis rule to be added with high confidence. Additional sections describe measurement frequency range (10 Hz to three times the maximum operating frequency, L232‑L236), sensor placement (two orthogonal radial transducers per bearing, vertical/horizontal preferred, L241‑L247), and the relationship between peak and RMS values (peak ≈ √2 × RMS for single‑frequency signals, L454‑L462), all of which support the evidence pattern for the rule._

### merge `chains` (+ ['rule_zone_exceed_alarm'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The document notes that the highest vibration occurs at resonance speeds (L626‑L627) and that a "trip multiplier" can be used to raise alarm/trip limits during acceleration/deceleration (L629‑L639). It also states that a 25 % change in vibration magnitude is considered significant (L658‑L660), justifying an increased evidence weight for baseline exceedance and the addition of a rule to handle transient excess vibration._

### merge `sources` (+ ['ISO-20816-4-2018'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The document notes that the highest vibration occurs at resonance speeds (L626‑L627) and that a "trip multiplier" can be used to raise alarm/trip limits during acceleration/deceleration (L629‑L639). It also states that a 25 % change in vibration magnitude is considered significant (L658‑L660), justifying an increased evidence weight for baseline exceedance and the addition of a rule to handle transient excess vibration._

### merge `evidence_weights` (+ ['baseline_exceeded'])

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
  "baseline_exceeded": 0.5,
  "teardown_correlation": 0.2,
  "envelope_bearing_peak": 0.7,
  "ser_above_threshold": 0.8
}
```

## File: `hypothesis_rules.json`

_The document notes that the highest vibration occurs at resonance speeds (L626‑L627) and that a "trip multiplier" can be used to raise alarm/trip limits during acceleration/deceleration (L629‑L639). It also states that a 25 % change in vibration magnitude is considered significant (L658‑L660), justifying an increased evidence weight for baseline exceedance and the addition of a rule to handle transient excess vibration._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_The document notes that the highest vibration occurs at resonance speeds (L626‑L627) and that a "trip multiplier" can be used to raise alarm/trip limits during acceleration/deceleration (L629‑L639). It also states that a 25 % change in vibration magnitude is considered significant (L658‑L660), justifying an increased evidence weight for baseline exceedance and the addition of a rule to handle transient excess vibration._

### merge `failure_modes` (+ ['FM_RES_RESONANCE'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_The document notes that the highest vibration occurs at resonance speeds (L626‑L627) and that a "trip multiplier" can be used to raise alarm/trip limits during acceleration/deceleration (L629‑L639). It also states that a 25 % change in vibration magnitude is considered significant (L658‑L660), justifying an increased evidence weight for baseline exceedance and the addition of a rule to handle transient excess vibration._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_The document notes that the highest vibration occurs at resonance speeds (L626‑L627) and that a "trip multiplier" can be used to raise alarm/trip limits during acceleration/deceleration (L629‑L639). It also states that a 25 % change in vibration magnitude is considered significant (L658‑L660), justifying an increased evidence weight for baseline exceedance and the addition of a rule to handle transient excess vibration._

### merge `chains` (+ ['R_TRIP_MULTIPLIER'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_ISO 20816‑9:2020 defines evaluation zones A‑D, with zone D indicating vibration levels that can cause damage (L396‑L408). The standard provides explicit numerical boundaries for displacement, velocity and acceleration in Tables 2‑4 (L432‑L436, L438‑L447, L470‑L477). By monitoring housing velocity sensors AN3‑AN10 and comparing measured RMS velocity, peak displacement and peak acceleration against the zone D limits, we can reliably detect the failure mode "Excessive Vibration – Zone D" with high confidence._

### merge `sources` (+ ['ISO20816-9-2020'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_ISO 20816‑9:2020 defines evaluation zones A‑D, with zone D indicating vibration levels that can cause damage (L396‑L408). The standard provides explicit numerical boundaries for displacement, velocity and acceleration in Tables 2‑4 (L432‑L436, L438‑L447, L470‑L477). By monitoring housing velocity sensors AN3‑AN10 and comparing measured RMS velocity, peak displacement and peak acceleration against the zone D limits, we can reliably detect the failure mode "Excessive Vibration – Zone D" with high confidence._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_ISO 20816‑9:2020 defines evaluation zones A‑D, with zone D indicating vibration levels that can cause damage (L396‑L408). The standard provides explicit numerical boundaries for displacement, velocity and acceleration in Tables 2‑4 (L432‑L436, L438‑L447, L470‑L477). By monitoring housing velocity sensors AN3‑AN10 and comparing measured RMS velocity, peak displacement and peak acceleration against the zone D limits, we can reliably detect the failure mode "Excessive Vibration – Zone D" with high confidence._

### merge `failure_modes` (+ ['excessive_vibration_zone_D'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_ISO 20816‑9:2020 defines evaluation zones A‑D, with zone D indicating vibration levels that can cause damage (L396‑L408). The standard provides explicit numerical boundaries for displacement, velocity and acceleration in Tables 2‑4 (L432‑L436, L438‑L447, L470‑L477). By monitoring housing velocity sensors AN3‑AN10 and comparing measured RMS velocity, peak displacement and peak acceleration against the zone D limits, we can reliably detect the failure mode "Excessive Vibration – Zone D" with high confidence._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_ISO 20816‑9:2020 defines evaluation zones A‑D, with zone D indicating vibration levels that can cause damage (L396‑L408). The standard provides explicit numerical boundaries for displacement, velocity and acceleration in Tables 2‑4 (L432‑L436, L438‑L447, L470‑L477). By monitoring housing velocity sensors AN3‑AN10 and comparing measured RMS velocity, peak displacement and peak acceleration against the zone D limits, we can reliably detect the failure mode "Excessive Vibration – Zone D" with high confidence._

### merge `chains` (+ ['rule_zone_D_excessive_vibration'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The brochure (L5, L19‑L22, L30‑L31, L40‑L42) explicitly promotes the combined use of oil‑particle and vibration data for wind‑turbine gearboxes, citing benefits such as higher fault‑development confidence, reduced false positives, and deployment without new hardware, which justifies adding a source entry, graph nodes, and a reasoning record to the knowledge base._

### merge `sources` (+ ['ONYX2026'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `knowledge_graph.json`

_The brochure (L5, L19‑L22, L30‑L31, L40‑L42) explicitly promotes the combined use of oil‑particle and vibration data for wind‑turbine gearboxes, citing benefits such as higher fault‑development confidence, reduced false positives, and deployment without new hardware, which justifies adding a source entry, graph nodes, and a reasoning record to the knowledge base._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_The brochure (L5, L19‑L22, L30‑L31, L40‑L42) explicitly promotes the combined use of oil‑particle and vibration data for wind‑turbine gearboxes, citing benefits such as higher fault‑development confidence, reduced false positives, and deployment without new hardware, which justifies adding a source entry, graph nodes, and a reasoning record to the knowledge base._

### merge `chains` (+ ['reason_ONYX2026'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The source document (order tracking.pdf) explicitly identifies a 37th order vibration component as originating from a 37‑blade fan, providing factual basis to add a failure mode for blade‑passing frequency faults and a corresponding hypothesis rule linking AN3 vibration sensor order spectra to fan blade issues. The evidence also supports increasing the physics_frequency_match weight, as order tracking reliably matches physical frequencies to failure modes (L645‑L648)._

### merge `sources` (+ ['order_tracking_1995'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The source document (order tracking.pdf) explicitly identifies a 37th order vibration component as originating from a 37‑blade fan, providing factual basis to add a failure mode for blade‑passing frequency faults and a corresponding hypothesis rule linking AN3 vibration sensor order spectra to fan blade issues. The evidence also supports increasing the physics_frequency_match weight, as order tracking reliably matches physical frequencies to failure modes (L645‑L648)._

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
  "baseline_exceeded": 0.5,
  "teardown_correlation": 0.2,
  "envelope_bearing_peak": 0.7,
  "ser_above_threshold": 0.8
}
```

## File: `hypothesis_rules.json`

_The source document (order tracking.pdf) explicitly identifies a 37th order vibration component as originating from a 37‑blade fan, providing factual basis to add a failure mode for blade‑passing frequency faults and a corresponding hypothesis rule linking AN3 vibration sensor order spectra to fan blade issues. The evidence also supports increasing the physics_frequency_match weight, as order tracking reliably matches physical frequencies to failure modes (L645‑L648)._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_The source document (order tracking.pdf) explicitly identifies a 37th order vibration component as originating from a 37‑blade fan, providing factual basis to add a failure mode for blade‑passing frequency faults and a corresponding hypothesis rule linking AN3 vibration sensor order spectra to fan blade issues. The evidence also supports increasing the physics_frequency_match weight, as order tracking reliably matches physical frequencies to failure modes (L645‑L648)._

### merge `failure_modes` (+ ['blade_passing_frequency'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_The source document (order tracking.pdf) explicitly identifies a 37th order vibration component as originating from a 37‑blade fan, providing factual basis to add a failure mode for blade‑passing frequency faults and a corresponding hypothesis rule linking AN3 vibration sensor order spectra to fan blade issues. The evidence also supports increasing the physics_frequency_match weight, as order tracking reliably matches physical frequencies to failure modes (L645‑L648)._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_The source document (order tracking.pdf) explicitly identifies a 37th order vibration component as originating from a 37‑blade fan, providing factual basis to add a failure mode for blade‑passing frequency faults and a corresponding hypothesis rule linking AN3 vibration sensor order spectra to fan blade issues. The evidence also supports increasing the physics_frequency_match weight, as order tracking reliably matches physical frequencies to failure modes (L645‑L648)._

### merge `chains` (+ ['rule_fan_blade_37th_order'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The bibliography entry is derived from the paper title and author list shown in lines L2‑L7. The hypothesis rule is supported by the discussion of missing values (L42‑L44) and multi‑resolution sampling (L59‑L62), as well as the practical evaluation on real‑world scenarios with missing data (L460‑L464)._

### merge `sources` (+ ['PINFDiT2026'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The bibliography entry is derived from the paper title and author list shown in lines L2‑L7. The hypothesis rule is supported by the discussion of missing values (L42‑L44) and multi‑resolution sampling (L59‑L62), as well as the practical evaluation on real‑world scenarios with missing data (L460‑L464)._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `sources_bibliography.json`

_The source document reports a robustness study of the physics‑informed refinement module, showing that RMSE improves as the number of Langevin refinement steps K increases from 10 to 20, with optimal performance around 20–30 steps and stability thereafter (L1110‑L1115). This empirical evidence supports adding a hypothesis rule that more refinement steps can lower prediction error in gearbox vibration analysis._

### merge `sources` (+ ['PINFDiT2026'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The source document reports a robustness study of the physics‑informed refinement module, showing that RMSE improves as the number of Langevin refinement steps K increases from 10 to 20, with optimal performance around 20–30 steps and stability thereafter (L1110‑L1115). This empirical evidence supports adding a hypothesis rule that more refinement steps can lower prediction error in gearbox vibration analysis._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `sources_bibliography.json`

_The source document (L2151‑L2153) explicitly reports that the Physics‑Informed component of PINFDiT consistently improves performance across datasets, justifying an increase in the physics_frequency_match evidence weight and the addition of a hypothesis rule linking physics‑informed sampling to reduced error in imputation tasks._

### merge `sources` (+ ['PINFDiT2026'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The source document (L2151‑L2153) explicitly reports that the Physics‑Informed component of PINFDiT consistently improves performance across datasets, justifying an increase in the physics_frequency_match evidence weight and the addition of a hypothesis rule linking physics‑informed sampling to reduced error in imputation tasks._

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
  "baseline_exceeded": 0.5,
  "teardown_correlation": 0.2,
  "envelope_bearing_peak": 0.7,
  "ser_above_threshold": 0.8
}
```

## File: `hypothesis_rules.json`

_The source document (L2151‑L2153) explicitly reports that the Physics‑Informed component of PINFDiT consistently improves performance across datasets, justifying an increase in the physics_frequency_match evidence weight and the addition of a hypothesis rule linking physics‑informed sampling to reduced error in imputation tasks._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `knowledge_graph.json`

_The source document (L2151‑L2153) explicitly reports that the Physics‑Informed component of PINFDiT consistently improves performance across datasets, justifying an increase in the physics_frequency_match evidence weight and the addition of a hypothesis rule linking physics‑informed sampling to reduced error in imputation tasks._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_The source document (L2151‑L2153) explicitly reports that the Physics‑Informed component of PINFDiT consistently improves performance across datasets, justifying an increase in the physics_frequency_match evidence weight and the addition of a hypothesis rule linking physics‑informed sampling to reduced error in imputation tasks._

### merge `chains` (+ ['physics_informed_improvement'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The source paper demonstrates that spectral kurtosis values of –1 identify pure sinusoidal (healthy) components, values >0 reveal non‑stationary signals such as damped sinusoids, and values ≈0 correspond to stationary noise. These observations (L682‑L686, L716‑L718, L724‑L725) provide a factual basis for a rule linking positive SK deviations at bearing‑related frequencies to bearing faults in a gearbox, justifying the added hypothesis rule, failure mode, and supporting graph elements._

### merge `sources` (+ ['SK_2015'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The source paper demonstrates that spectral kurtosis values of –1 identify pure sinusoidal (healthy) components, values >0 reveal non‑stationary signals such as damped sinusoids, and values ≈0 correspond to stationary noise. These observations (L682‑L686, L716‑L718, L724‑L725) provide a factual basis for a rule linking positive SK deviations at bearing‑related frequencies to bearing faults in a gearbox, justifying the added hypothesis rule, failure mode, and supporting graph elements._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_The source paper demonstrates that spectral kurtosis values of –1 identify pure sinusoidal (healthy) components, values >0 reveal non‑stationary signals such as damped sinusoids, and values ≈0 correspond to stationary noise. These observations (L682‑L686, L716‑L718, L724‑L725) provide a factual basis for a rule linking positive SK deviations at bearing‑related frequencies to bearing faults in a gearbox, justifying the added hypothesis rule, failure mode, and supporting graph elements._

### merge `failure_modes` (+ ['bearing_fault'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_The source paper demonstrates that spectral kurtosis values of –1 identify pure sinusoidal (healthy) components, values >0 reveal non‑stationary signals such as damped sinusoids, and values ≈0 correspond to stationary noise. These observations (L682‑L686, L716‑L718, L724‑L725) provide a factual basis for a rule linking positive SK deviations at bearing‑related frequencies to bearing faults in a gearbox, justifying the added hypothesis rule, failure mode, and supporting graph elements._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_The source paper demonstrates that spectral kurtosis values of –1 identify pure sinusoidal (healthy) components, values >0 reveal non‑stationary signals such as damped sinusoids, and values ≈0 correspond to stationary noise. These observations (L682‑L686, L716‑L718, L724‑L725) provide a factual basis for a rule linking positive SK deviations at bearing‑related frequencies to bearing faults in a gearbox, justifying the added hypothesis rule, failure mode, and supporting graph elements._

### merge `chains` (+ ['SK_BEARING_FAULT_001'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The source document explicitly states that eccentric or misshapen gears cause rpm to modulate the gear mesh, producing sidebands in the spectrum (L706‑L710). This factual statement supports adding a hypothesis rule linking observed sidebands to a gear eccentricity failure mode, along with a corresponding failure mode definition and graph representation._

### merge `sources` (+ ['toaz_vib_analysis_2024'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The source document explicitly states that eccentric or misshapen gears cause rpm to modulate the gear mesh, producing sidebands in the spectrum (L706‑L710). This factual statement supports adding a hypothesis rule linking observed sidebands to a gear eccentricity failure mode, along with a corresponding failure mode definition and graph representation._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_The source document explicitly states that eccentric or misshapen gears cause rpm to modulate the gear mesh, producing sidebands in the spectrum (L706‑L710). This factual statement supports adding a hypothesis rule linking observed sidebands to a gear eccentricity failure mode, along with a corresponding failure mode definition and graph representation._

### merge `failure_modes` (+ ['gear_eccentricity'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_The source document explicitly states that eccentric or misshapen gears cause rpm to modulate the gear mesh, producing sidebands in the spectrum (L706‑L710). This factual statement supports adding a hypothesis rule linking observed sidebands to a gear eccentricity failure mode, along with a corresponding failure mode definition and graph representation._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_The source document explicitly states that eccentric or misshapen gears cause rpm to modulate the gear mesh, producing sidebands in the spectrum (L706‑L710). This factual statement supports adding a hypothesis rule linking observed sidebands to a gear eccentricity failure mode, along with a corresponding failure mode definition and graph representation._

### merge `chains` (+ ['rule_sidebands_gear_eccentricity'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The source document explains that logarithmic amplitude scaling translates the spectrum without altering its shape (L1109-L1118), which supports adding a hypothesis rule that fault signatures remain consistent across amplification changes, and the reasoning block documents this logic with citations._

### merge `sources` (+ ['toaz_info_vibration_analysis'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The source document explains that logarithmic amplitude scaling translates the spectrum without altering its shape (L1109-L1118), which supports adding a hypothesis rule that fault signatures remain consistent across amplification changes, and the reasoning block documents this logic with citations._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `reasoning.json`

_The source document explains that logarithmic amplitude scaling translates the spectrum without altering its shape (L1109-L1118), which supports adding a hypothesis rule that fault signatures remain consistent across amplification changes, and the reasoning block documents this logic with citations._

### merge `chains` (+ ['log_scale_consistency'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `gear_failures.json`

_The source document describes data validity issues related to accelerometer cables (random noise and 60 Hz contamination) (L2450-L2452), temperature overload causing desensitization above ~200 °F (L2455-L2457), and physical damage to the piezo‑electric element reducing resonant frequency and sensitivity (L2458-L2461). These observations support the addition of three new failure modes with corresponding symptoms and recommended actions._

### merge `failure_modes` (+ ['accelerometer_cable_fault', 'accelerometer_temperature_overload', 'accelerometer_physical_damage'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `sources_bibliography.json`

_The source document provides explicit sensor locations for AN3‑AN10 (L261‑L268) and a table of actual gearbox damages deemed detectable through vibration analysis (L302‑L310). These facts support the addition of bibliography entry for the dataset, new failure mode definitions matching each listed damage, hypothesis rules linking the relevant sensors to those failure modes, graph nodes/edges to represent monitoring relationships, and a reasoning chain for the high‑speed stage scuffing rule._

### merge `sources` (+ ['NREL2021Benchmark'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The source document provides explicit sensor locations for AN3‑AN10 (L261‑L268) and a table of actual gearbox damages deemed detectable through vibration analysis (L302‑L310). These facts support the addition of bibliography entry for the dataset, new failure mode definitions matching each listed damage, hypothesis rules linking the relevant sensors to those failure modes, graph nodes/edges to represent monitoring relationships, and a reasoning chain for the high‑speed stage scuffing rule._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_The source document provides explicit sensor locations for AN3‑AN10 (L261‑L268) and a table of actual gearbox damages deemed detectable through vibration analysis (L302‑L310). These facts support the addition of bibliography entry for the dataset, new failure mode definitions matching each listed damage, hypothesis rules linking the relevant sensors to those failure modes, graph nodes/edges to represent monitoring relationships, and a reasoning chain for the high‑speed stage scuffing rule._

### merge `failure_modes` (+ ['FM_HS_ST_Scuffing', 'FM_HS_SH_Bearing_Overheat', 'FM_IMS_ST_Fretting', 'FM_IMS_SH_Upwind_Bearing_Damage', 'FM_Annulus_Ring_Gear_Scuffing'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_The source document provides explicit sensor locations for AN3‑AN10 (L261‑L268) and a table of actual gearbox damages deemed detectable through vibration analysis (L302‑L310). These facts support the addition of bibliography entry for the dataset, new failure mode definitions matching each listed damage, hypothesis rules linking the relevant sensors to those failure modes, graph nodes/edges to represent monitoring relationships, and a reasoning chain for the high‑speed stage scuffing rule._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_The source document provides explicit sensor locations for AN3‑AN10 (L261‑L268) and a table of actual gearbox damages deemed detectable through vibration analysis (L302‑L310). These facts support the addition of bibliography entry for the dataset, new failure mode definitions matching each listed damage, hypothesis rules linking the relevant sensors to those failure modes, graph nodes/edges to represent monitoring relationships, and a reasoning chain for the high‑speed stage scuffing rule._

### merge `chains` (+ ['RULE_HS_ST_SCUFF'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## File: `sources_bibliography.json`

_The source document describes NREL's focused instrumentation of gearboxes to study bearing axial cracking (L282‑L286) and uses this failure mode as a case study for reliability assessment (L306‑L308). The frequency reference file defines a planetary defects band of 8000‑18000 Hz monitored by sensors AN3, AN4, and AN10, which aligns with the envelope analysis approach for detecting axial cracking. These facts justify adding a new hypothesis rule, failure mode entry, bibliography record, graph nodes/edges, and reasoning chain._

### merge `sources` (+ ['wind-capabilities-technology-innovation'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src1": {
    "filename": "bearing damage and failure analysis.pdf"
  },
  "BDFA_2024": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2024,
    "type": "report"
  },
  "BDFA2025": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF Group"
    ],
    "year": 2025,
    "type": "report",
    "url": null,
    "notes": "Publication by SKF Group, \u00a9 2025"
  },
  "GridFM2026": {
    "title": "GridFM: A Physics-Informed Foundation Model for Multi-Task Energy Forecasting Using Real-Time NYISO Data",
    "authors": [
      "Ali Sayghe",
      "Mohammed Ahmed Mousa",
      "Salem Batiyah",
      "Abdulrahman Husawi",
      "Mansour Almuwallad"
    ],
    "year": 2026,
    "type": "journal",
    "url": "https://doi.org/10.3390/en19020357",
    "notes": "Introduces a physics\u2011informed foundation model (GridFM) for multi\u2011task energy forecasting; not directly related to wind\u2011turbine gearbox vibration analysis."
  },
  "gridfm2026": {
    "title": "GridFM: A Multi-Task Learning Framework with Adaptive Coupling Constraints for Integrated Grid Forecasting",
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
    "notes": "Describes a multi\u2011task learning model that jointly forecasts load demand, locational marginal prices, carbon emissions and renewable generation, achieving significant MAPE improvements over baselines."
  },
  "ISO20816-1-2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [
      "ISO Technical Committee 108"
    ],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO20816-2-2017": {
    "title": "Mechanical vibration \u2013 Evaluation of machine vibration by measurements on rotating shafts \u2013 Part 2: Guidelines for the application of ISO 10816",
    "authors": [
      "International Organization for Standardization"
    ],
    "year": 2017,
    "type": "standard",
    "notes": "Source document providing guidance on vibration displacement, bearing clearance and low\u2011frequency velocity measurement."
  },
  "ISO20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "url": "https://www.iso.org/standard/75673.html",
    "notes": "First edition, replaces ISO 7919\u20113:2009 and ISO 10816\u20113:2009"
  },
  "ISO20816-3": {
    "title": "ISO 20816-3:2022 Mechanical vibration \u2013 Part 3: Evaluation of machine vibration by measurements on non-rotating parts \u2013 Horizontal axis wind turbines with gearbox",
    "authors": [],
    "year": 2022,
    "type": "standard"
  },
  "Rathbone1939": {
    "title": "TC Vibration Tolerances, Power Plant Engineering",
    "authors": [
      "Rathbone"
    ],
    "year": 1939,
    "type": "report"
  },
  "ISO20816-4-2018": {
    "title": "Mechanical vibration \u2013 Measurement and evaluation of machine vibration \u2013 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [
      "International Organization for Standardisation (ISO)"
    ],
    "year": 2018,
    "type": "standard",
    "notes": "Defines evaluation zones (A\u2011D), ALARM and TRIP limits, measurement procedures and sensor placement for gas\u2011turbine gearboxes."
  },
  "ISO-20816-4-2018": {
    "title": "ISO 20816-4:2018 \u2013 Mechanical vibration \u2013 Evaluation of machine vibration \u2013 Part 4: Wind turbines \u2013 Gearboxes",
    "authors": [
      "International Organiza
```

## File: `hypothesis_rules.json`

_The source document describes NREL's focused instrumentation of gearboxes to study bearing axial cracking (L282‑L286) and uses this failure mode as a case study for reliability assessment (L306‑L308). The frequency reference file defines a planetary defects band of 8000‑18000 Hz monitored by sensors AN3, AN4, and AN10, which aligns with the envelope analysis approach for detecting axial cracking. These facts justify adding a new hypothesis rule, failure mode entry, bibliography record, graph nodes/edges, and reasoning chain._

### append to `hypothesis_rules`

```json
[
  {
    "id": "R_LOCK_NUT_LOOSE",
    "failure_mode": "Lock nut loose",
    "component": "bearing",
    "source_ids": [],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "envelope_analysis",
        "rms"
      ],
      "conditions": [
        "increased noise",
        "elevated temperature"
      ]
    },
    "note": "A loose bearing lock nut allows the inner ring to creep, raising vibration and temperature."
  },
  {
    "id": "rule_indentations_particles",
    "failure_mode": "Indentations from particles",
    "component": "Rolling element bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "high_frequency_band_8000_18000hz"
      ]
    },
    "note": "Indentations from hard particles create localized over\u2011loading, leading to spalling that starts at the back end of the dent."
  },
  {
    "id": "rule_current_leakage_erosion",
    "failure_mode": "Current leakage erosion",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "microcrater_pattern_4000_10500hz"
      ]
    },
    "note": "Micro\u2011craters and fluting observed in the inner ring raceway indicate current leakage erosion caused by inadequate electrical grounding."
  },
  {
    "id": "rule_false_brinnelling",
    "failure_mode": "False brinelling",
    "component": "Bearing raceway",
    "source_ids": [
      "BDFA_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "low_speed_band_500_5000hz",
        "standstill_vibration"
      ]
    },
    "note": "Marks at roller spacing on a stationary bearing, produced by vibration at standstill, are characteristic of false brinelling."
  },
  {
    "id": "ISO20816_shaft_pp_disp",
    "failure_mode": "shaft_vibration_excess",
    "component": "shaft",
    "source_ids": [
      "ISO20816-1-2016"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8"
      ],
      "analyses": [
        "peak_to_peak_displacement"
      ],
      "conditions": [
        "measurement_quantity=peak-to-peak displacement",
        "value exceeds guideline for shaft vibration"
      ]
    },
    "note": "ISO 20816-1:2016 states that the preferred measurement quantity for shaft vibration is peak\u2011to\u2011peak displacement (L314\u2011L316) and describes methods for absolute shaft vibration measurement (L288\u2011L295)."
  },
  {
    "id": "ISO20816-2-2017_rule_1",
    "failure_mode": "excessive_bearing_housing_vibration",
    "component": "bearing housing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "radial vibration magnitude exceeds the Zone B/C boundary for bearing housing"
      ]
    },
    "note": "Applies to radial vibration measured on main bearing housings/pedestals as defined in ISO 20816\u20112."
  },
  {
    "id": "R_low_speed_displacement",
    "failure_mode": "bearing_housing_displacement_excess",
    "component": "bearing",
    "source_ids": [
      "ISO20816-2-2017"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "velocity",
        "displacement"
      ],
      "conditions": [
        "speed < rated_speed",
        "displacement > bearing_clearance_factor"
      ]
    },
    "note": "Applies when low\u2011speed run\u2011down shows displacement growth despite acceptable velocity levels."
  },
  {
    "id": "ISO20816-3-2022_rule_25pct_change",
    "failure_mode": "incipient_damage",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-3-2022"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "trend_change"
      ],
      "conditions": [
        "steady_state"
      ]
    },
    "note": "A change in broad\u2011band vibration magnitude exceeding 25\u202f% of the Zone\u202fB/C boundary is considered significant and should trigger diagnostic investigation."
  },
  {
    "id": "HR_LOW_SPEED_DISP",
    "failure_mode": "FM_LOW_SPEED_DISP",
    "component": "bearing_housing",
    "source_ids": [
      "ISO20816-3"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "speed_low"
      ]
    },
    "note": "Rule derived from ISO 20816\u20113 discussion of displacement increase at low frequencies and its impact on bearing housing and ancillary equipment."
  },
  {
    "id": "rule_zone_exceed_alarm",
    "failure_mode": "excessive_vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO20816-4-2018"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN5",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "vibration zone C or D exceeded",
        "ALARM limit breached"
      ]
    },
    "note": "Applies to both radial and axial vibration of bearing housings and shafts as defined in ISO\u202f20816\u20114."
  },
  {
    "id": "R_TRIP_MULTIPLIER",
    "failure_mode": "Transient excess vibration",
    "component": "gearbox",
    "source_ids": [
      "ISO-20816-4-2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms",
        "envelope_analysis"
      ],
      "conditions": [
        "acceleration",
        "deceleration",
        "trip_multiplier_active"
      ]
    },
    "note": "Applies when vibration exceeds alarm during acceleration/deceleration but a trip multiplier is defined, allowing higher transient limits."
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "failure_mode": "excessive_vibration_zone_D",
    "component": "gearbox housing",
    "source_ids": [
      "ISO20816-9-2020"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms_velocity",
        "peak_displacement",
        "peak_acceleration"
      ],
      "conditions": [
        "measurement exceeds zone D boundary for velocity, displacement or acceleration"
      ]
    },
    "note": "Applies to steady\u2011state measurements on housing; transient conditions are out of scope"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "failure_mode": "blade_passing_frequency",
    "component": "generator_cooling_fan",
    "source_ids": [
      "order_tracking_1995"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3"
      ],
      "analyses": [
        "order_spectrum"
      ],
      "conditions": [
        "high_amplitude_at_37th_order"
      ]
    },
    "note": "Detects fan blade fault via 37th order resonance"
  },
  {
    "id": "physics_informed_diffusion_missing_data",
    "failure_mode": "forecast_error_increase_due_to_missing_data",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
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
        "masking_strategy",
        "physics_guided_correction"
      ],
      "conditions": [
        "missing_values",
        "multi_resolution"
      ]
    },
    "note": "The paper demonstrates a masking strategy and physics\u2011guided diffusion correction that improve forecasting accuracy under missing and multi\u2011resolution data conditions, which can be leveraged for gearbox vibration time\u2011series."
  },
  {
    "id": "physics_refinement_steps",
    "failure_mode": "prediction_error",
    "component": "gearbox_vibration",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "rmse_improvement"
      ],
      "conditions": [
        "refinement_steps_between_10_and_30"
      ]
    },
    "note": "Increasing the number of physics\u2011informed Langevin refinement steps (K) consistently reduces RMSE up to an optimal range (\u224820\u201330 steps) and remains stable beyond that point."
  },
  {
    "id": "physics_informed_improvement",
    "failure_mode": "model_underperformance",
    "component": "PINFDiT",
    "source_ids": [
      "PINFDiT2026"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [],
      "analyses": [
        "imputation_accuracy"
      ],
      "conditions": [
        "physics_informed_enabled"
      ]
    },
    "note": "Physics\u2011informed sampling consistently lowers MSE/MAE across datasets."
  },
  {
    "id": "SK_BEARING_FAULT_001",
    "failure_mode": "bearing_fault",
    "component": "gearbox_bearing",
    "source_ids": [
      "SK_2015"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "spectral_kurtosis"
      ],
      "conditions": [
        "SK \u2248 -1 at a frequency indicates a constant\u2011amplitude sinusoid (healthy component)",
        "SK > 0 at a frequency indicates a non\u2011stationary component (potential bearing fault)",
        "SK \u2248 0 indicates stationary noise"
      ]
    },
    "note": "Derived from simulated mixture experiments where SK negative peaks correspond to pure sinusoids and positive peaks to damped/non\u2011stationary signals."
  },
  {
    "id": "rule_sidebands_gear_eccentricity",
    "failure_mode": "gear_eccentricity",
    "component": "gearbox",
    "source_ids": [
      "toaz_vib_analysis_2024"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "sideband_analysis"
      ],
      "conditions": [
        "modulation_present"
      ]
    },
    "note": "Sidebands around the gear mesh frequency indicate eccentric or misshapen gears."
  },
  {
    "id": "log_scale_consistency",
    "failure_mode": "consistent_fault_signature",
    "component": "gearbox",
    "source_ids": [
      "toaz_info_vibration_analysis"
    ],
    "confidence_if_matched": "medium",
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
        "log_spectrum"
      ],
      "conditions": [
        "amplification_change"
      ]
    },
    "note": "Logarithmic amplitude scaling translates the spectrum without altering its shape, allowing fault signatures to be compared across different gain settings."
  },
  {
    "id": "RULE_HS_ST_SCUFF",
    "failure_mode": "FM_HS_ST_Scuffing",
    "component": "High\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN7",
        "AN8",
        "AN9"
      ],
      "analyses": [
        "rms",
        "spectral_peak"
      ],
      "conditions": [
        "elevated vibration on HS\u2011SH radial and bearing sensors"
      ]
    },
    "note": "Based on Table\u202f5 damage list indicating HS\u2011ST gear set scuffing is detectable via vibration analysis (L302\u2011L305). Sensors AN7\u2011AN9 are mounted on the high\u2011speed shaft and its bearings (L261\u2011L268)."
  },
  {
    "id": "RULE_HS_SH_BEARING_OVERHEAT",
    "failure_mode": "FM_HS_SH_Bearing_Overheat",
    "component": "High\u2011Speed Shaft Downwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN9"
      ],
      "analyses": [
        "envelope",
        "temperature_correlation"
      ],
      "conditions": [
        "persistent high envelope amplitude on downwind bearing sensor"
      ]
    },
    "note": "Table\u202f5 lists downwind bearing overheating as detectable (L305\u2011L306); sensor AN9 monitors this bearing (L267\u2011L268)."
  },
  {
    "id": "RULE_IMS_ST_FRETTING",
    "failure_mode": "FM_IMS_ST_Fretting",
    "component": "Intermediate\u2011Speed Stage Gear Set",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN6"
      ],
      "analyses": [
        "fft",
        "sideband_analysis"
      ],
      "conditions": [
        "presence of sidebands around IMS gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 reports IMS\u2011ST gear set fretting/corrosion/scuffing as detectable (L306\u2011L307); sensor AN6 is on the IMS\u2011SH (L264\u2011L266)."
  },
  {
    "id": "RULE_IMS_SH_UP_BEARING_DAMAGE",
    "failure_mode": "FM_IMS_SH_Upwind_Bearing_Damage",
    "component": "Intermediate\u2011Speed Shaft Upwind Bearing",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN5"
      ],
      "analyses": [
        "rms",
        "bearing_frequency_peaks"
      ],
      "conditions": [
        "elevated vibration on LS\u2011SH radial sensor indicating bearing defect"
      ]
    },
    "note": "Table\u202f5 notes upwind bearing assembly damage (L307\u2011L308); sensor AN5 monitors LS\u2011SH radial (L263\u2011L264) which is colocated with the upwind bearing."
  },
  {
    "id": "RULE_ANNULUS_RING_SCUFF",
    "failure_mode": "FM_Annulus_Ring_Gear_Scuffing",
    "component": "Annulus/Ring Gear",
    "source_ids": [
      "NREL2021Benchmark"
    ],
    "confidence_if_matched": "high",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4"
      ],
      "analyses": [
        "spectral_kurtosis",
        "gear_mesh_frequency"
      ],
      "conditions": [
        "increased kurtosis and amplitude at ring gear mesh frequency"
      ]
    },
    "note": "Table\u202f5 includes annulus/ring gear scuffing as detectable (L309\u2011L310); sensors AN3 and AN4 are ring gear radial sensors (L261\u2011L262)."
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "failure_mode": "bearing_axial_cracking",
    "component": "gearbox bearing",
    "source_ids": [
      "wind-capabilities-technology-innovation"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "envelope_analysis"
      ],
      "conditions": [
        "frequency_band_8000_18000_hz"
      ]
    },
    "note": "Based on NREL study of gearbox bearing axial cracking and the frequency band defined for planetary defects."
  }
]
```

## File: `gear_failures.json`

_The source document describes NREL's focused instrumentation of gearboxes to study bearing axial cracking (L282‑L286) and uses this failure mode as a case study for reliability assessment (L306‑L308). The frequency reference file defines a planetary defects band of 8000‑18000 Hz monitored by sensors AN3, AN4, and AN10, which aligns with the envelope analysis approach for detecting axial cracking. These facts justify adding a new hypothesis rule, failure mode entry, bibliography record, graph nodes/edges, and reasoning chain._

### merge `failure_modes` (+ ['bearing_axial_cracking'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "FM_CREEP": {
    "name": "Creep of Bearing Rings",
    "description": "A gradual movement of the inner or outer ring relative to its seat caused by unbalanced loads or a loose lock nut, leading to increased noise, heat and poor positioning.",
    "symptoms": [
      "Increased vibration and noise levels",
      "Elevated bearing temperature",
      "Misalignment of the bearing on its shaft or housing"
    ],
    "recommended_actions": [
      "Eliminate the source of unbalance",
      "Re\u2011balance the machine",
      "Tighten the lock nut and secure it with a lock washer",
      "Verify correct fits and re\u2011install the bearing if necessary"
    ]
  },
  "FM_FALSE_BRINELLING": {
    "name": "False Brinelling",
    "description": "Shallow depressions on the raceway caused by micro\u2011movements or vibrations while the bearing is stationary, often appearing at rolling\u2011element spacing.",
    "symptoms": [
      "Reddish\u2011brown or mirror\u2011like depressions on the raceway",
      "Localized wear at rolling\u2011element spacing",
      "Noise increase during standstill periods"
    ],
    "recommended_actions": [
      "Periodically rotate the shaft during standby",
      "Isolate the bearing from external vibrations where possible",
      "Inspect and replace seals to prevent contaminant ingress"
    ]
  },
  "FM_ELECTRICAL_EROSION": {
    "name": "Electrical Erosion (Excessive Current / Current Leakage)",
    "description": "Damage caused by electric currents passing between bearing rings via the rolling elements, producing localized heating, craters, and fluting patterns.",
    "symptoms": [
      "Craters or shallow pits on raceways and rolling elements",
      "Fluting patterns parallel to the rolling direction",
      "Discoloration (dull to dark grey) of balls or rollers",
      "Increased vibration and noise"
    ],
    "recommended_actions": [
      "Ensure proper grounding of the equipment",
      "Use insulated bearings or coating where grounding is insufficient",
      "Inspect electrical insulation and wiring for faults",
      "Replace damaged bearings promptly"
    ]
  },
  "FM_OVERLOAD_DEFORMATION": {
    "name": "Overload Deformation (Plastic Deformation)",
    "description": "Permanent deformation of bearing components caused by static overload, shock loads, or improper handling, resulting in dents, nicks, or cage deformation.",
    "symptoms": [
      "Visible dents or nicks on raceways at rolling\u2011element spacing",
      "Deformed cage or distorted bearing geometry",
      "High noise and vibration levels during operation"
    ],
    "recommended_actions": [
      "Avoid shock loading and handle bearings with care",
      "Use proper mounting tools and procedures",
      "Replace deformed bearings before service"
    ]
  },
  "FM_INDENTATIONS_FROM_PARTICLES": {
    "name": "Indentations from Particles (Surface Damage)",
    "description": "Indentations created when solid contaminants are over\u2011rolled into the raceway, acting as stress concentrators that can initiate fatigue and spalling.",
    "symptoms": [
      "Small indentations on raceways, often at rolling\u2011element spacing",
      "Raised material around indentation edges",
      "Progressive spalling originating from the indentation"
    ],
    "recommended_actions": [
      "Maintain lubricant cleanliness and replace seals regularly",
      "Prevent ingress of solid particles through proper sealing",
      "Handle and mount bearings in clean environments"
    ]
  },
  "FM_indentations_particles": {
    "name": "Indentations from particles",
    "description": "Localized over\u2011loading caused by hard or soft particles that over\u2011roll the raceway, creating dents with raised rims that initiate fatigue spalling.",
    "symptoms": [
      "Small dents or raised rims on the raceway surface",
      "Spalling that starts at the back end of the indentation",
      "Visible grinding lines at the bottom of the dent"
    ],
```

## File: `knowledge_graph.json`

_The source document describes NREL's focused instrumentation of gearboxes to study bearing axial cracking (L282‑L286) and uses this failure mode as a case study for reliability assessment (L306‑L308). The frequency reference file defines a planetary defects band of 8000‑18000 Hz monitored by sensors AN3, AN4, and AN10, which aligns with the envelope analysis approach for detecting axial cracking. These facts justify adding a new hypothesis rule, failure mode entry, bibliography record, graph nodes/edges, and reasoning chain._

### append to `nodes`

```json
[
  {
    "id": "src1",
    "type": "source",
    "label": "bearing damage and failure analysis.pdf",
    "source_id": "src1"
  },
  {
    "id": "AN3",
    "type": "sensor",
    "label": "AN3",
    "sensor_id": "AN3",
    "source_id": "src1"
  },
  {
    "id": "AN4",
    "type": "sensor",
    "label": "AN4",
    "sensor_id": "AN4",
    "source_id": "src1"
  },
  {
    "id": "AN5",
    "type": "sensor",
    "label": "AN5",
    "sensor_id": "AN5",
    "source_id": "src1"
  },
  {
    "id": "AN6",
    "type": "sensor",
    "label": "AN6",
    "sensor_id": "AN6",
    "source_id": "src1"
  },
  {
    "id": "AN7",
    "type": "sensor",
    "label": "AN7",
    "sensor_id": "AN7",
    "source_id": "src1"
  },
  {
    "id": "AN8",
    "type": "sensor",
    "label": "AN8",
    "sensor_id": "AN8",
    "source_id": "src1"
  },
  {
    "id": "AN9",
    "type": "sensor",
    "label": "AN9",
    "sensor_id": "AN9",
    "source_id": "src1"
  },
  {
    "id": "AN10",
    "type": "sensor",
    "label": "AN10",
    "sensor_id": "AN10",
    "source_id": "src1"
  },
  {
    "id": "m_temp",
    "type": "metric",
    "label": "Temperature",
    "metric_key": "temperature",
    "source_id": "src1"
  },
  {
    "id": "m_vib",
    "type": "metric",
    "label": "Vibration",
    "metric_key": "vibration",
    "source_id": "src1"
  },
  {
    "id": "m_noise",
    "type": "metric",
    "label": "Noise",
    "metric_key": "noise",
    "source_id": "src1"
  },
  {
    "id": "m_lub",
    "type": "metric",
    "label": "Lubrication condition",
    "metric_key": "lubrication",
    "source_id": "src1"
  },
  {
    "id": "c_bearing",
    "type": "component",
    "label": "Rolling bearing",
    "component_id": "c_bearing",
    "source_id": "src1"
  },
  {
    "id": "c_seal",
    "type": "component",
    "label": "Seal",
    "component_id": "c_seal",
    "source_id": "src1"
  },
  {
    "id": "c_lubricant",
    "type": "component",
    "label": "Lubricant",
    "component_id": "c_lubricant",
    "source_id": "src1"
  },
  {
    "id": "c_shaft",
    "type": "component",
    "label": "Shaft",
    "component_id": "c_shaft",
    "source_id": "src1"
  },
  {
    "id": "c_housing",
    "type": "component",
    "label": "Housing",
    "component_id": "c_housing",
    "source_id": "src1"
  },
  {
    "id": "fm_rcf",
    "type": "failure_mode",
    "label": "Rolling contact fatigue",
    "failure_mode_id": "fm_rcf",
    "source_id": "src1"
  },
  {
    "id": "fm_wear",
    "type": "failure_mode",
    "label": "Wear",
    "failure_mode_id": "fm_wear",
    "source_id": "src1"
  },
  {
    "id": "fm_corr",
    "type": "failure_mode",
    "label": "Corrosion",
    "failure_mode_id": "fm_corr",
    "source_id": "src1"
  },
  {
    "id": "fm_elec",
    "type": "failure_mode",
    "label": "Electrical erosion",
    "failure_mode_id": "fm_elec",
    "source_id": "src1"
  },
  {
    "id": "fm_plastic",
    "type": "failure_mode",
    "label": "Plastic deformation",
    "failure_mode_id": "fm_plastic",
    "source_id": "src1"
  },
  {
    "id": "fm_crack",
    "type": "failure_mode",
    "label": "Cracking and fracture",
    "failure_mode_id": "fm_crack",
    "source_id": "src1"
  },
  {
    "id": "fm_lubprob",
    "type": "failure_mode",
    "label": "Lubrication problem",
    "failure_mode_id": "fm_lubprob",
    "source_id": "src1"
  },
  {
    "id": "fm_contam",
    "type": "failure_mode",
    "label": "Contamination",
    "failure_mode_id": "fm_contam",
    "source_id": "src1"
  },
  {
    "id": "fm_misal",
    "type": "failure_mode",
    "label": "Misalignment",
    "failure_mode_id": "fm_misal",
    "source_id": "src1"
  },
  {
    "id": "fm_overload",
    "type": "failure_mode",
    "label": "Overload deformation",
    "failure_mode_id": "fm_overload",
    "source_id": "src1"
  },
  {
    "id": "SRC_BDFA2025",
    "type": "source",
    "label": "Bearing Damage and Failure Analysis"
  },
  {
    "id": "FM_peeling",
    "type": "failure_mode",
    "label": "Peeling"
  },
  {
    "id": "FM_pitting",
    "type": "failure_mode",
    "label": "Pitting"
  },
  {
    "id": "FM_plastic_deformation_overload",
    "type": "failure_mode",
    "label": "Plastic Deformation (Overload)"
  },
  {
    "id": "FM_polishing_wear",
    "type": "failure_mode",
    "label": "Polishing Wear"
  },
  {
    "id": "FM_premature_fatigue",
    "type": "failure_mode",
    "label": "Premature Fatigue"
  },
  {
    "id": "FM_primary_iso_failure_mode",
    "type": "failure_mode",
    "label": "Primary ISO Failure Mode"
  },
  {
    "id": "FM_rehardening",
    "type": "failure_mode",
    "label": "Rehardening"
  },
  {
    "id": "FM_residual_stress",
    "type": "failure_mode",
    "label": "Residual Stress"
  },
  {
    "id": "FM_rolling_element_spacing",
    "type": "failure_mode",
    "label": "Rolling Element Spacing"
  },
  {
    "id": "FM_rolling_contact_fatigue",
    "type": "failure_mode",
    "label": "Rolling Contact Fatigue"
  },
  {
    "id": "FM_running_in",
    "type": "failure_mode",
    "label": "Running\u2011in"
  },
  {
    "id": "FM_rust",
    "type": "failure_mode",
    "label": "Rust"
  },
  {
    "id": "FM_scoring",
    "type": "failure_mode",
    "label": "Scoring"
  },
  {
    "id": "FM_scratching",
    "type": "failure_mode",
    "label": "Scratching"
  },
  {
    "id": "FM_scuffing",
    "type": "failure_mode",
    "label": "Scuffing"
  },
  {
    "id": "FM_seizing",
    "type": "failure_mode",
    "label": "Seizing"
  },
  {
    "id": "FM_skidding",
    "type": "failure_mode",
    "label": "Skidding"
  },
  {
    "id": "FM_smearing",
    "type": "failure_mode",
    "label": "Smearing"
  },
  {
    "id": "FM_smoothing",
    "type": "failure_mode",
    "label": "Smoothing"
  },
  {
    "id": "FM_spalling",
    "type": "failure_mode",
    "label": "Spalling"
  },
  {
    "id": "FM_surface_distress",
    "type": "failure_mode",
    "label": "Surface Distress"
  },
  {
    "id": "FM_surface_initiated_fatigue",
    "type": "failure_mode",
    "label": "Surface Initiated Fatigue"
  },
  {
    "id": "FM_thermal_cracking",
    "type": "failure_mode",
    "label": "Thermal Cracking"
  },
  {
    "id": "FM_true_brinelling",
    "type": "failure_mode",
    "label": "True Brinelling"
  },
  {
    "id": "FM_transition_fit",
    "type": "failure_mode",
    "label": "Transition Fit"
  },
  {
    "id": "FM_washboarding",
    "type": "failure_mode",
    "label": "Washboarding"
  },
  {
    "id": "FM_wear",
    "type": "failure_mode",
    "label": "Wear"
  },
  {
    "id": "FM_white_etching_cracks",
    "type": "failure_mode",
    "label": "White Etching Cracks"
  },
  {
    "id": "disp_metric",
    "type": "metric",
    "label": "Displacement"
  },
  {
    "id": "bearing_housing_displacement_excess",
    "type": "failure_mode",
    "label": "Excess Bearing Housing Displacement"
  },
  {
    "id": "bearing",
    "type": "component",
    "label": "Bearing"
  },
  {
    "id": "ISO20816-2-2017",
    "type": "source",
    "label": "ISO 20816\u20112:2017"
  },
  {
    "id": "ISO20816-3-2022",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "rule_25pct_change",
    "type": "rule",
    "label": "25\u202f% Zone\u202fB/C change rule"
  },
  {
    "id": "node_FM_LOW_SPEED_DISP",
    "type": "failure_mode",
    "label": "Low Speed Displacement Concern"
  },
  {
    "id": "node_bearing_housing",
    "type": "component",
    "label": "Bearing Housing"
  },
  {
    "id": "node_ISO20816-3",
    "type": "source",
    "label": "ISO 20816\u20113:2022"
  },
  {
    "id": "node_AN5",
    "type": "sensor",
    "label": "AN5 (Low Speed Shaft)"
  },
  {
    "id": "node_rule_zone_exceed_alarm",
    "type": "rule",
    "label": "Zone Exceed Alarm Rule"
  },
  {
    "id": "node_failure_excessive_vibration",
    "type": "failure_mode",
    "label": "Excessive Vibration"
  },
  {
    "id": "node_component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "node_source_ISO20816-4-2018",
    "type": "source",
    "label": "ISO\u202f20816\u20114\u202f2018"
  },
  {
    "id": "FM_RES_RESONANCE",
    "type": "failure_mode",
    "label": "Resonance\u2011induced vibration increase"
  },
  {
    "id": "COMP_GEARBOX",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "SRC_ISO20816_4",
    "type": "source",
    "label": "ISO\u201120816\u20114\u20112018"
  },
  {
    "id": "RULE_TRIP_MULTIPLIER",
    "type": "rule",
    "label": "Trip multiplier rule"
  },
  {
    "id": "excessive_vibration_zone_D",
    "type": "failure_mode",
    "label": "Excessive Vibration \u2013 Zone D"
  },
  {
    "id": "rule_zone_D_excessive_vibration",
    "type": "rule",
    "label": "Rule: Zone D Vibration Exceeds Limits"
  },
  {
    "id": "ISO20816-9-2020",
    "type": "source",
    "label": "ISO 20816\u20119:2020"
  },
  {
    "id": "source_ONYX2026",
    "type": "source",
    "label": "Oil & Vibration Condition Monitoring for Wind Turbines"
  },
  {
    "id": "component_gearbox",
    "type": "component",
    "label": "Gearbox"
  },
  {
    "id": "source_order_tracking_1995",
    "type": "source",
    "label": "Order Tracking Analysis (1995)"
  },
  {
    "id": "fm_blade_passing_frequency",
    "type": "failure_mode",
    "label": "Blade Passing Frequency Fault"
  },
  {
    "id": "rule_fan_blade_37th_order",
    "type": "rule",
    "label": "Detect 37th order fan blade fault"
  },
  {
    "id": "node_source_PINFDiT2026",
    "type": "source",
    "label": "PINFDiT2026"
  },
  {
    "id": "node_rule_physics_informed_improvement",
    "type": "rule",
    "label": "physics_informed_improvement"
  },
  {
    "id": "node_SK_2015",
    "type": "source",
    "label": "Spectral Kurtosis Theory (2015)"
  },
  {
    "id": "node_SK_BEARING_FAULT_001",
    "type": "rule",
    "label": "SK Bearing Fault Rule"
  },
  {
    "id": "node_bearing_fault",
    "type": "failure_mode",
    "label": "Bearing Fault"
  },
  {
    "id": "node_gearbox_bearing",
    "type": "component",
    "label": "Gearbox Bearing"
  },
  {
    "id": "node_rule_sidebands_gear_eccentricity",
    "type": "rule",
    "label": "Sidebands \u2192 Gear Eccentricity"
  },
  {
    "id": "node_failure_gear_eccentricity",
    "type": "failure_mode",
    "label": "Gear Eccentricity"
  },
  {
    "id": "node_source_toaz_vib_analysis_2024",
    "type": "source",
    "label": "Vibration Analysis Report"
  },
  {
    "id": "FM_HS_ST_Scuffing",
    "type": "failure_mode",
    "label": "High\u2011Speed Stage Gear Set Scuffing"
  },
  {
    "id": "FM_HS_SH_Bearing_Overheat",
    "type": "failure_mode",
    "label": "HS\u2011SH Downwind Bearing Overheating"
  },
  {
    "id": "FM_IMS_ST_Fretting",
    "type": "failure_mode",
    "label": "Intermediate\u2011Speed Stage Gear Set Fretting"
  },
  {
    "id": "FM_IMS_SH_Upwind_Bearing_Damage",
    "type": "failure_mode",
    "label": "IMS\u2011SH Upwind Bearing Damage"
  },
  {
    "id": "FM_Annulus_Ring_Gear_Scuffing",
    "type": "failure_mode",
    "label": "Annulus/Ring Gear Scuffing"
  },
  {
    "id": "NREL2021Benchmark",
    "type": "source",
    "label": "NREL Benchmark Dataset"
  },
  {
    "id": "fm_bearing_axial_cracking",
    "type": "failure_mode",
    "label": "Gearbox Bearing Axial Cracking"
  },
  {
    "id": "rule_bearing_axial_cracking_detection",
    "type": "component",
    "label": "Rule: Bearing Axial Cracking Detection"
  }
]
```

### append to `edges`

```json
[
  {
    "id": "e1",
    "from": "m_temp",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e2",
    "from": "m_vib",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule2"
  },
  {
    "id": "e3",
    "from": "m_noise",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule3"
  },
  {
    "id": "e4",
    "from": "m_lub",
    "to": "c_bearing",
    "relation": "monitors",
    "rule_id": "rule1"
  },
  {
    "id": "e5",
    "from": "fm_lubprob",
    "to": "m_temp",
    "relation": "affects",
    "rule_id": "rule1"
  },
  {
    "id": "e6",
    "from": "fm_contam",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule2"
  },
  {
    "id": "e7",
    "from": "fm_misal",
    "to": "m_noise",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e8",
    "from": "fm_misal",
    "to": "m_vib",
    "relation": "affects",
    "rule_id": "rule3"
  },
  {
    "id": "e9",
    "from": "c_seal",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule4"
  },
  {
    "id": "e10",
    "from": "c_lubricant",
    "to": "c_bearing",
    "relation": "supports",
    "rule_id": "rule1"
  },
  {
    "id": "e11",
    "from": "c_shaft",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "e12",
    "from": "c_housing",
    "to": "c_bearing",
    "relation": "mounts",
    "rule_id": "rule5"
  },
  {
    "id": "E_peeling",
    "from": "SRC_BDFA2025",
    "to": "FM_peeling",
    "relation": "supports"
  },
  {
    "id": "E_pitting",
    "from": "SRC_BDFA2025",
    "to": "FM_pitting",
    "relation": "supports"
  },
  {
    "id": "E_plastic_deformation_overload",
    "from": "SRC_BDFA2025",
    "to": "FM_plastic_deformation_overload",
    "relation": "supports"
  },
  {
    "id": "E_polishing_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_polishing_wear",
    "relation": "supports"
  },
  {
    "id": "E_premature_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_premature_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_primary_iso_failure_mode",
    "from": "SRC_BDFA2025",
    "to": "FM_primary_iso_failure_mode",
    "relation": "supports"
  },
  {
    "id": "E_rehardening",
    "from": "SRC_BDFA2025",
    "to": "FM_rehardening",
    "relation": "supports"
  },
  {
    "id": "E_residual_stress",
    "from": "SRC_BDFA2025",
    "to": "FM_residual_stress",
    "relation": "supports"
  },
  {
    "id": "E_rolling_element_spacing",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_element_spacing",
    "relation": "supports"
  },
  {
    "id": "E_rolling_contact_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_rolling_contact_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_running_in",
    "from": "SRC_BDFA2025",
    "to": "FM_running_in",
    "relation": "supports"
  },
  {
    "id": "E_rust",
    "from": "SRC_BDFA2025",
    "to": "FM_rust",
    "relation": "supports"
  },
  {
    "id": "E_scoring",
    "from": "SRC_BDFA2025",
    "to": "FM_scoring",
    "relation": "supports"
  },
  {
    "id": "E_scratching",
    "from": "SRC_BDFA2025",
    "to": "FM_scratching",
    "relation": "supports"
  },
  {
    "id": "E_scuffing",
    "from": "SRC_BDFA2025",
    "to": "FM_scuffing",
    "relation": "supports"
  },
  {
    "id": "E_seizing",
    "from": "SRC_BDFA2025",
    "to": "FM_seizing",
    "relation": "supports"
  },
  {
    "id": "E_skidding",
    "from": "SRC_BDFA2025",
    "to": "FM_skidding",
    "relation": "supports"
  },
  {
    "id": "E_smearing",
    "from": "SRC_BDFA2025",
    "to": "FM_smearing",
    "relation": "supports"
  },
  {
    "id": "E_smoothing",
    "from": "SRC_BDFA2025",
    "to": "FM_smoothing",
    "relation": "supports"
  },
  {
    "id": "E_spalling",
    "from": "SRC_BDFA2025",
    "to": "FM_spalling",
    "relation": "supports"
  },
  {
    "id": "E_surface_distress",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_distress",
    "relation": "supports"
  },
  {
    "id": "E_surface_initiated_fatigue",
    "from": "SRC_BDFA2025",
    "to": "FM_surface_initiated_fatigue",
    "relation": "supports"
  },
  {
    "id": "E_thermal_cracking",
    "from": "SRC_BDFA2025",
    "to": "FM_thermal_cracking",
    "relation": "supports"
  },
  {
    "id": "E_true_brinelling",
    "from": "SRC_BDFA2025",
    "to": "FM_true_brinelling",
    "relation": "supports"
  },
  {
    "id": "E_transition_fit",
    "from": "SRC_BDFA2025",
    "to": "FM_transition_fit",
    "relation": "supports"
  },
  {
    "id": "E_washboarding",
    "from": "SRC_BDFA2025",
    "to": "FM_washboarding",
    "relation": "supports"
  },
  {
    "id": "E_wear",
    "from": "SRC_BDFA2025",
    "to": "FM_wear",
    "relation": "supports"
  },
  {
    "id": "E_white_etching_cracks",
    "from": "SRC_BDFA2025",
    "to": "FM_white_etching_cracks",
    "relation": "supports"
  },
  {
    "id": "edge_rule_to_source",
    "from": "rule_25pct_change",
    "to": "ISO20816-3-2022",
    "relation": "supports",
    "rule_id": "ISO20816-3-2022_rule_25pct_change"
  },
  {
    "id": "edge_AN5_monitors_FM",
    "from": "node_AN5",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "monitors",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_FM_affects_bearing",
    "from": "node_FM_LOW_SPEED_DISP",
    "to": "node_bearing_housing",
    "relation": "affects"
  },
  {
    "id": "edge_source_supports_rule",
    "from": "node_ISO20816-3",
    "to": "node_FM_LOW_SPEED_DISP",
    "relation": "supports",
    "rule_id": "HR_LOW_SPEED_DISP"
  },
  {
    "id": "edge_rule_to_failure",
    "from": "node_rule_zone_exceed_alarm",
    "to": "node_failure_excessive_vibration",
    "relation": "indicates",
    "rule_id": "rule_zone_exceed_alarm"
  },
  {
    "id": "edge_failure_to_component",
    "from": "node_failure_excessive_vibration",
    "to": "node_component_gearbox",
    "relation": "affects"
  },
  {
    "id": "E1",
    "from": "FM_RES_RESONANCE",
    "to": "COMP_GEARBOX",
    "relation": "affects"
  },
  {
    "id": "E2",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "FM_RES_RESONANCE",
    "relation": "monitors",
    "rule_id": "R_TRIP_MULTIPLIER"
  },
  {
    "id": "E3",
    "from": "RULE_TRIP_MULTIPLIER",
    "to": "SRC_ISO20816_4",
    "relation": "supports"
  },
  {
    "id": "edge_ONYX2026_supports_gearbox",
    "from": "source_ONYX2026",
    "to": "component_gearbox",
    "relation": "supports"
  },
  {
    "id": "edge_source_to_rule_physics_informed",
    "from": "node_source_PINFDiT2026",
    "to": "node_rule_physics_informed_improvement",
    "relation": "supports",
    "rule_id": null
  },
  {
    "id": "edge_rule_to_component",
    "from": "node_rule_sidebands_gear_eccentricity",
    "to": "node_component_gearbox",
    "relation": "affects",
    "rule_id": "rule_sidebands_gear_eccentricity"
  }
]
```

## File: `reasoning.json`

_The source document describes NREL's focused instrumentation of gearboxes to study bearing axial cracking (L282‑L286) and uses this failure mode as a case study for reliability assessment (L306‑L308). The frequency reference file defines a planetary defects band of 8000‑18000 Hz monitored by sensors AN3, AN4, and AN10, which aligns with the envelope analysis approach for detecting axial cracking. These facts justify adding a new hypothesis rule, failure mode entry, bibliography record, graph nodes/edges, and reasoning chain._

### merge `chains` (+ ['rule_bearing_axial_cracking_detection'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule1": {
    "summary": "An increase in bearing temperature is a strong indicator of a lubrication problem such as insufficient lubricant, wrong type, or excess lubricant.",
    "steps": [
      {
        "kind": "observation",
        "text": "Temperature at bearing positions rises above normal operating levels."
      },
      {
        "kind": "condition_check",
        "text": "Check lubrication condition: amount, type, and interval of lubricant."
      },
      {
        "kind": "inference",
        "text": "If temperature is high and lubrication is inadequate or excessive, the root cause is a lubrication problem."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 419,
        "line_end": 424,
        "excerpt": "It is important to monitor the operating temperature at bearing positions . If the operating conditions have not been altered, an increase in temperature is often an indication of imminent bearing damage."
      }
    ]
  },
  "rule2": {
    "summary": "Solid particle contamination that over\u2011rolls raceways creates indentations that initiate surface fatigue, leading to spalling and increased vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Presence of hard particles entering the bearing through seals."
      },
      {
        "kind": "condition_check",
        "text": "Inspect raceways for indentations and early spall formation."
      },
      {
        "kind": "inference",
        "text": "Indentations caused by contaminants generate surface\u2011initiated fatigue, which manifests as higher vibration amplitudes."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 211,
        "line_end": 218,
        "excerpt": "When contaminants in the form of particles get into the bearing through the seals, they can be over\u2011rolled by the rolling elements . The over\u2011rolling creates indentations in the raceways ... surface fatigue is initiated and the metal will start to break away from the raceway . This is called spalling."
      }
    ]
  },
  "rule3": {
    "summary": "Misalignment of seals or housing creates abnormal contact, which raises both noise and vibration levels.",
    "steps": [
      {
        "kind": "observation",
        "text": "Elevated noise and vibration are detected during operation."
      },
      {
        "kind": "condition_check",
        "text": "Verify alignment of external (housing) seals and overall housing/shaft alignment."
      },
      {
        "kind": "inference",
        "text": "If misalignment is present, the resulting seal rubbing and uneven load distribution cause the observed noise and vibration."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 977,
        "line_end": 982,
        "excerpt": "Any misalignment of the shaft relative to the housing or the housing seal can cause a non\u2011contact or gap type seal to rub . This condition can elevate temperatures, increase noise levels and accelerate wear during the initial running\u2011in period."
      }
    ]
  },
  "rule4": {
    "summary": "Seals are intended to keep lubricants in and contaminants out, directly supporting bearing operation.",
    "steps": [
      {
        "kind": "observation",
        "text": "Seal condition (wear, damage, orientation) is examined."
      },
      {
        "kind": "inference",
        "text": "Properly functioning seals support bearing reliability."
      }
    ],
    "source_citations": [
      {
        "source_id": "src1",
        "document": "bearing damage and failure analysis.pdf",
        "line_start": 292,
        "line_end": 295,
        "excerpt": "The purpose of a seal is to keep lubricants
```

## Publish

```bash
py -m src.gearbox_analyst knowledge publish --proposal 2026-06-19T09-19-07
```
