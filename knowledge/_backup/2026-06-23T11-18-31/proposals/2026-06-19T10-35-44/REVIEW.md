# Knowledge compile proposal — review

**Proposal ID:** `2026-06-19T10-35-44`
**Created:** 2026-06-19T10:35:44.856114+00:00

## Source documents

- `55207-2012-05GRCPhase1and2Overview.pdf` (hash `86411922…`)
- `bearing damage and failure analysis.pdf` (hash `f9474ccf…`)
- `Vibration Condition Monitoring Benchmarking Datasets (1).pdf` (hash `187b2acd…`)

## Proposed changes

## File: `reasoning.json`

_The source document (NREL_GRC_2012) provides multiple observations of non‑torque loads, bearing and gear load variations, misalignment, and surface damage (edge loading, micropitting) that directly support the existing hypothesis rules. Each rule now includes a concise reasoning chain with specific line‑referenced citations from the paper, ensuring that the knowledge base is grounded in documented evidence._

### merge `chains` (+ ['rule_hss_scuffing', 'rule_ims_gear_damage', 'rule_hs_downwind_bearing', 'rule_ims_bearing_an6', 'rule_planetary_ring_sun', 'rule_planet_carrier_bearing', 'rule_misalignment', 'rule_imbalance', 'rule_non_torque_loads', 'rule_bearing_false_brinnelling', 'rule_bearing_electrical_erosion', 'rule_iso_zone_exceedance', 'rule_modulation_sidebands_gear'])

**Before:**
```json
{
  "rule_hss_scuffing": {
    "summary": "If gmf_660_hz_harmonics_elevated; SER on AN7, conclude scuffing on hs st gear set (rule `rule_hss_scuffing`). SER > 3.0 and multiple GMF harmonics favor scuffing over polishing",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN7 using analyses: gear_mesh_frequency, sideband_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_660_hz_harmonics_elevated; SER."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank scuffing on hs st gear set at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "If gmf_172_5_hz_energy_elevated on AN6, conclude fretting corrosion, scuffing, polishing wear on ims st gear set (rule `rule_ims_gear_damage`). NREL round robin: ISGM damage signatures weak in vibration; trend and baseline critical",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: fft, band_energy, trend_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_172_5_hz_energy_elevated."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank fretting corrosion, scuffing, polishing wear on ims st gear set at confidence `medium`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_round_robin",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "If BPFI_or_BPFO_peak on AN9, conclude overheating, bearing damage, dents on hs sh downwind bearings (rule `rule_hs_downwind_bearing`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN9 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_or_BPFO_peak."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank overheating, bearing damage, dents on hs sh downwind bearings at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "If BPFI_peak on AN6, conclude assembly damage, dents, bearing damage on ims sh bearings (rule `rule_ims_bearing_an6`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_peak."
      }
```

**After (proposed):**
```json
{
  "rule_hss_scuffing": {
    "summary": "The damaged gearbox exhibited scuffing on the high\u2011speed stage gear set, matching the hypothesis rule for HS\u2011ST gear scuffing.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 lists damage #1 as \"HS\u2011ST gear set Scuffing\"."
      },
      {
        "kind": "inference",
        "text": "Therefore the condition aligns with rule_hss_scuffing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 302,
        "line_end": 304,
        "excerpt": "Damage # Component Mode\\n1 HS\u2011ST gear set Scuffing"
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "The IMS\u2011ST gear set showed multiple damage mechanisms (fretting corrosion, scuffing, polishing wear) as recorded in Table\u202f5, supporting the rule for IMS gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #3 lists \"IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes map to the rule's listed failure_mode array."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 305,
        "line_end": 306,
        "excerpt": "3 IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear"
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "Overheating was observed on the high\u2011speed shaft downwind bearings, matching the rule for HS\u2011SH downwind bearing overheating.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #2 records \"HS\u2011SH downwind bearings Overheating\"."
      },
      {
        "kind": "inference",
        "text": "This directly satisfies rule_hs_downwind_bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 304,
        "line_end": 305,
        "excerpt": "2 HS\u2011SH downwind bearings Overheating"
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "Damage to IMS\u2011SH upwind and downwind bearings (assembly damage, dents, scuffing) is documented, supporting the rule that sensor AN6 (mounted on IMS\u2011SH) can detect bearing damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #4 and #5 describe IMS\u2011SH upwind bearing and downwind bearings with assembly damage, scuffing, dents."
      },
      {
        "kind": "condition_check",
        "text": "Sensor AN6 is located on IMS\u2011SH (radial) per Table\u202f3."
      },
      {
        "kind": "inference",
        "text": "Thus AN6 can capture the bearing damage indicated by rule_ims_bearing_an6."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 306,
        "line_end": 308,
        "excerpt": "4 IMS\u2011SH upwind bearing Assembly damage, scuffing, dents\\n5 IMS\u2011SH downwind bearings Assembly damage, dents"
      }
    ]
  },
  "rule_planetary_ring_sun": {
    "summary": "Scuffing, polishing wear, and fretting corrosion were observed on the annulus/ring gear and sun pinion, aligning with the rule for planetary ring/sun damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #6 lists \"Annulus/ring gear, or sun pinion Scuffing and polishing, fretting corrosion\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes correspond to t
```

## File: `sources_bibliography.json`

_The source document provides explicit descriptions of surface damage, dents, spalls, false brinelling, electrical erosion, misalignment, imbalance, and ISO failure‑mode classification, which directly support the added failure modes and the reasoning for each hypothesis rule (citations L722‑L746, L728‑L734, L41, L1180‑L1182, L1220‑L1222, L35‑L42, L30‑L33)._

### merge `sources` (+ ['bearing_damage_analysis_2026'])

**Before:**
```json
{
  "nrel_grc_benchmark": {
    "title": "NREL Gearbox Reliability Collaborative (GRC) Benchmark Datasets",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2011,
    "type": "dataset",
    "url": "https://www.nrel.gov/wind/nwtc/gears-datasets.html",
    "notes": "Healthy (H1\u2013H10) and damaged (D1\u2013D10) dynamometer recordings; Table 5 damage inventory."
  },
  "nrel_failure_analysis_sr5000": {
    "title": "Gearbox Reliability Collaborative Failure Analysis Report",
    "report_id": "NREL/SR-5000-53062",
    "authors": [
      "Sheng, S.",
      "Link, H.",
      "LaCava, W.",
      "van Dam, J.",
      "McNiff, B.",
      "Schmidt, M.",
      "Fingersh, L.J."
    ],
    "year": 2011,
    "type": "report",
    "url": "https://www.nrel.gov/docs/fy11osti/53062.pdf",
    "notes": "Teardown findings, failure modes, and vibration detectability for GRC gearbox."
  },
  "nrel_round_robin": {
    "title": "NREL GRC Vibration Analysis Round Robin",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2013,
    "type": "study",
    "notes": "Analyst consensus on weak IMS gear signatures; envelope bearing peaks on AN6 (Figures 4.7\u20134.8); trend analysis guidance."
  },
  "internal_hypothesis_rules": {
    "title": "Gearbox Analyst POC \u2014 Hypothesis Rule Engineering",
    "authors": [
      "MI Onyx POC"
    ],
    "year": 2024,
    "type": "internal",
    "notes": "Rule weights and disambiguation matrix derived from NREL references and signal-processing validation on D1\u2013D10."
  },
  "NREL_GRC_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "B. McNiff",
      "W. LaCava",
      "H. Link"
    ],
    "year": 2012,
    "type": "conference paper",
    "url": "http://www.osti.gov/bridge",
    "notes": "Presented at the 2012 Leuven Conference on Noise and Vibration Engineering"
  },
  "bearing_damage_analysis_2026": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": "Comprehensive SKF publication covering bearing failure mechanisms, inspection, troubleshooting and ISO classification."
  },
  "ISO_20816_1_2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO_20816-2_2017": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings and rated speeds of 1\u202f500 r/min, 1\u202f800 r/min, 3\u202f000 r/min and 3\u202f600 r/min",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "notes": "First edition 2022\u201110; replaces ISO 7919\u20113 and ISO 10816\u20113"
  },
  "ISO_20816_4_2018": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibrations \u2014 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [],
    "year": 2018,
    "type": "standard",
    "url": null,
    "notes": "Provides evaluation zones (A\u2011D) for RMS vibration of non\u2011rotating parts and shaft\u2011relative vibration, defines ALARM/TRIP limits, and introduces the \u201ctrip multiplier\u201d for transient operation."
  },
  "ISO_20816-9_2020": {
    "title":
```

**After (proposed):**
```json
{
  "nrel_grc_benchmark": {
    "title": "NREL Gearbox Reliability Collaborative (GRC) Benchmark Datasets",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2011,
    "type": "dataset",
    "url": "https://www.nrel.gov/wind/nwtc/gears-datasets.html",
    "notes": "Healthy (H1\u2013H10) and damaged (D1\u2013D10) dynamometer recordings; Table 5 damage inventory."
  },
  "nrel_failure_analysis_sr5000": {
    "title": "Gearbox Reliability Collaborative Failure Analysis Report",
    "report_id": "NREL/SR-5000-53062",
    "authors": [
      "Sheng, S.",
      "Link, H.",
      "LaCava, W.",
      "van Dam, J.",
      "McNiff, B.",
      "Schmidt, M.",
      "Fingersh, L.J."
    ],
    "year": 2011,
    "type": "report",
    "url": "https://www.nrel.gov/docs/fy11osti/53062.pdf",
    "notes": "Teardown findings, failure modes, and vibration detectability for GRC gearbox."
  },
  "nrel_round_robin": {
    "title": "NREL GRC Vibration Analysis Round Robin",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2013,
    "type": "study",
    "notes": "Analyst consensus on weak IMS gear signatures; envelope bearing peaks on AN6 (Figures 4.7\u20134.8); trend analysis guidance."
  },
  "internal_hypothesis_rules": {
    "title": "Gearbox Analyst POC \u2014 Hypothesis Rule Engineering",
    "authors": [
      "MI Onyx POC"
    ],
    "year": 2024,
    "type": "internal",
    "notes": "Rule weights and disambiguation matrix derived from NREL references and signal-processing validation on D1\u2013D10."
  },
  "NREL_GRC_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "B. McNiff",
      "W. LaCava",
      "H. Link"
    ],
    "year": 2012,
    "type": "conference paper",
    "url": "http://www.osti.gov/bridge",
    "notes": "Presented at the 2012 Leuven Conference on Noise and Vibration Engineering"
  },
  "bearing_damage_analysis_2026": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2020,
    "type": "report",
    "url": null,
    "notes": "Source document used for extracting failure mode information."
  },
  "ISO_20816_1_2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO_20816-2_2017": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings and rated speeds of 1\u202f500 r/min, 1\u202f800 r/min, 3\u202f000 r/min and 3\u202f600 r/min",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "notes": "First edition 2022\u201110; replaces ISO 7919\u20113 and ISO 10816\u20113"
  },
  "ISO_20816_4_2018": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibrations \u2014 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [],
    "year": 2018,
    "type": "standard",
    "url": null,
    "notes": "Provides evaluation zones (A\u2011D) for RMS vibration of non\u2011rotating parts and shaft\u2011relative vibration, defines ALARM/TRIP limits, and introduces the \u201ctrip multiplier\u201d for transient operation."
  },
  "ISO_20816-9_2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluatio
```

## File: `gear_failures.json`

_The source document provides explicit descriptions of surface damage, dents, spalls, false brinelling, electrical erosion, misalignment, imbalance, and ISO failure‑mode classification, which directly support the added failure modes and the reasoning for each hypothesis rule (citations L722‑L746, L728‑L734, L41, L1180‑L1182, L1220‑L1222, L35‑L42, L30‑L33)._

### merge `failure_modes` (+ ['spalling', 'false_brinnelling', 'dents'])

**Before:**
```json
{
  "scuffing": {
    "id": "scuffing",
    "name": "Scuffing",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_1",
      "damage_3",
      "damage_4",
      "damage_6"
    ],
    "description": "Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.",
    "causes": [
      "Oil starvation",
      "High contact stress",
      "Assembly damage",
      "Loss-of-oil events"
    ],
    "progression": "Localized scoring \u2192 widespread scuffing \u2192 elevated GMF harmonics and sidebands \u2192 secondary bearing damage",
    "vibration_indicators": {
      "time_domain": [
        "Elevated RMS at affected stage sensors",
        "Increased crest factor"
      ],
      "frequency_domain": [
        "GMF harmonics (1x, 2x, 3x) elevated",
        "Sidebands around GMF spaced at shaft frequency",
        "SER > 1.0; severe scuffing SER > 3.0 at HSS GMF (NREL Ch.3)"
      ],
      "features": [
        "FM0 elevated",
        "Sideband Index elevated",
        "Sideband Level Factor elevated"
      ]
    },
    "gmf_targets": {
      "planetary_stage": {
        "hz_at_1800": 36.45,
        "harmonics": [
          72.9,
          109.35
        ]
      },
      "intermediate_stage": {
        "hz_at_1800": 172.5
      },
      "high_speed_stage": {
        "hz_at_1800": 660.0,
        "harmonics": [
          1320,
          1980
        ]
      }
    },
    "recommended_analyses": [
      "fft",
      "gear_mesh_frequency",
      "sideband_analysis",
      "band_energy",
      "baseline_comparison"
    ],
    "primary_sensors": {
      "high_speed_stage": [
        "AN7"
      ],
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4",
        "AN10"
      ]
    },
    "recommended_actions": [
      "Inspect lubrication system",
      "Schedule borescope or teardown of affected stage",
      "Compare trend to healthy baseline"
    ]
  },
  "fretting_corrosion": {
    "id": "fretting_corrosion",
    "name": "Fretting Corrosion",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6",
      "damage_7"
    ],
    "description": "Micro-welding and oxidation at contacting surfaces under low amplitude oscillation; confirmed on IMS gear set, ring/sun, and planet carrier bearing.",
    "causes": [
      "Micro-motion at fits",
      "Vibration-induced fretting",
      "Assembly tolerances"
    ],
    "progression": "Gradual surface degradation \u2192 rising broadband energy \u2192 subtle GMF sideband growth over time",
    "vibration_indicators": {
      "time_domain": [
        "Gradual RMS increase",
        "Kurtosis may remain near normal early"
      ],
      "frequency_domain": [
        "Subtle GMF sideband growth",
        "Trending band energy increase",
        "Planetary: elevated kurtosis on filtered 8-18 kHz band (AN3/AN4) in some test cases"
      ]
    },
    "recommended_analyses": [
      "trend_analysis",
      "baseline_comparison",
      "fft",
      "band_energy",
      "envelope_analysis"
    ],
    "primary_sensors": {
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4"
      ],
      "planet_carrier": [
        "AN10"
      ]
    },
    "recommended_actions": [
      "Monitor trend over multiple recordings",
      "Inspect planet carrier and ring gear interfaces"
    ]
  },
  "polishing_wear": {
    "id": "polishing_wear",
    "name": "Polishing Wear",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6"
    ],
    "description": "Smooth wear of tooth surfaces; associated with distributed gear wear rather than discrete tooth faults.",
    "causes": [
      "Normal wear under load",
      "Contaminated lubricant",
      "Extended operation"
    ],
    
```

**After (proposed):**
```json
{
  "scuffing": {
    "id": "scuffing",
    "name": "Scuffing",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_1",
      "damage_3",
      "damage_4",
      "damage_6"
    ],
    "description": "Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.",
    "causes": [
      "Oil starvation",
      "High contact stress",
      "Assembly damage",
      "Loss-of-oil events"
    ],
    "progression": "Localized scoring \u2192 widespread scuffing \u2192 elevated GMF harmonics and sidebands \u2192 secondary bearing damage",
    "vibration_indicators": {
      "time_domain": [
        "Elevated RMS at affected stage sensors",
        "Increased crest factor"
      ],
      "frequency_domain": [
        "GMF harmonics (1x, 2x, 3x) elevated",
        "Sidebands around GMF spaced at shaft frequency",
        "SER > 1.0; severe scuffing SER > 3.0 at HSS GMF (NREL Ch.3)"
      ],
      "features": [
        "FM0 elevated",
        "Sideband Index elevated",
        "Sideband Level Factor elevated"
      ]
    },
    "gmf_targets": {
      "planetary_stage": {
        "hz_at_1800": 36.45,
        "harmonics": [
          72.9,
          109.35
        ]
      },
      "intermediate_stage": {
        "hz_at_1800": 172.5
      },
      "high_speed_stage": {
        "hz_at_1800": 660.0,
        "harmonics": [
          1320,
          1980
        ]
      }
    },
    "recommended_analyses": [
      "fft",
      "gear_mesh_frequency",
      "sideband_analysis",
      "band_energy",
      "baseline_comparison"
    ],
    "primary_sensors": {
      "high_speed_stage": [
        "AN7"
      ],
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4",
        "AN10"
      ]
    },
    "recommended_actions": [
      "Inspect lubrication system",
      "Schedule borescope or teardown of affected stage",
      "Compare trend to healthy baseline"
    ]
  },
  "fretting_corrosion": {
    "id": "fretting_corrosion",
    "name": "Fretting Corrosion",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6",
      "damage_7"
    ],
    "description": "Micro-welding and oxidation at contacting surfaces under low amplitude oscillation; confirmed on IMS gear set, ring/sun, and planet carrier bearing.",
    "causes": [
      "Micro-motion at fits",
      "Vibration-induced fretting",
      "Assembly tolerances"
    ],
    "progression": "Gradual surface degradation \u2192 rising broadband energy \u2192 subtle GMF sideband growth over time",
    "vibration_indicators": {
      "time_domain": [
        "Gradual RMS increase",
        "Kurtosis may remain near normal early"
      ],
      "frequency_domain": [
        "Subtle GMF sideband growth",
        "Trending band energy increase",
        "Planetary: elevated kurtosis on filtered 8-18 kHz band (AN3/AN4) in some test cases"
      ]
    },
    "recommended_analyses": [
      "trend_analysis",
      "baseline_comparison",
      "fft",
      "band_energy",
      "envelope_analysis"
    ],
    "primary_sensors": {
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4"
      ],
      "planet_carrier": [
        "AN10"
      ]
    },
    "recommended_actions": [
      "Monitor trend over multiple recordings",
      "Inspect planet carrier and ring gear interfaces"
    ]
  },
  "polishing_wear": {
    "id": "polishing_wear",
    "name": "Polishing Wear",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6"
    ],
    "description": "Smooth wear of tooth surfaces; associated with distributed gear wear rather than discrete tooth faults.",
    "causes": [
      "Normal wear under load",
      "Contaminated lubricant",
      "Extended operation"
    ],
    
```

## File: `reasoning.json`

_The source document provides explicit descriptions of surface damage, dents, spalls, false brinelling, electrical erosion, misalignment, imbalance, and ISO failure‑mode classification, which directly support the added failure modes and the reasoning for each hypothesis rule (citations L722‑L746, L728‑L734, L41, L1180‑L1182, L1220‑L1222, L35‑L42, L30‑L33)._

### merge `chains` (+ ['rule_hss_scuffing', 'rule_ims_gear_damage', 'rule_hs_downwind_bearing', 'rule_ims_bearing_an6', 'rule_planetary_ring_sun', 'rule_planet_carrier_bearing', 'rule_misalignment', 'rule_imbalance', 'rule_non_torque_loads', 'rule_bearing_false_brinnelling', 'rule_bearing_electrical_erosion', 'rule_iso_zone_exceedance', 'rule_modulation_sidebands_gear'])

**Before:**
```json
{
  "rule_hss_scuffing": {
    "summary": "If gmf_660_hz_harmonics_elevated; SER on AN7, conclude scuffing on hs st gear set (rule `rule_hss_scuffing`). SER > 3.0 and multiple GMF harmonics favor scuffing over polishing",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN7 using analyses: gear_mesh_frequency, sideband_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_660_hz_harmonics_elevated; SER."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank scuffing on hs st gear set at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "If gmf_172_5_hz_energy_elevated on AN6, conclude fretting corrosion, scuffing, polishing wear on ims st gear set (rule `rule_ims_gear_damage`). NREL round robin: ISGM damage signatures weak in vibration; trend and baseline critical",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: fft, band_energy, trend_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_172_5_hz_energy_elevated."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank fretting corrosion, scuffing, polishing wear on ims st gear set at confidence `medium`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_round_robin",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "If BPFI_or_BPFO_peak on AN9, conclude overheating, bearing damage, dents on hs sh downwind bearings (rule `rule_hs_downwind_bearing`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN9 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_or_BPFO_peak."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank overheating, bearing damage, dents on hs sh downwind bearings at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "If BPFI_peak on AN6, conclude assembly damage, dents, bearing damage on ims sh bearings (rule `rule_ims_bearing_an6`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_peak."
      }
```

**After (proposed):**
```json
{
  "rule_hss_scuffing": {
    "summary": "The damaged gearbox exhibited scuffing on the high\u2011speed stage gear set, matching the hypothesis rule for HS\u2011ST gear scuffing.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 lists damage #1 as \"HS\u2011ST gear set Scuffing\"."
      },
      {
        "kind": "inference",
        "text": "Therefore the condition aligns with rule_hss_scuffing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 302,
        "line_end": 304,
        "excerpt": "Damage # Component Mode\\n1 HS\u2011ST gear set Scuffing"
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "The IMS\u2011ST gear set showed multiple damage mechanisms (fretting corrosion, scuffing, polishing wear) as recorded in Table\u202f5, supporting the rule for IMS gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #3 lists \"IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes map to the rule's listed failure_mode array."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 305,
        "line_end": 306,
        "excerpt": "3 IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear"
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "Overheating was observed on the high\u2011speed shaft downwind bearings, matching the rule for HS\u2011SH downwind bearing overheating.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #2 records \"HS\u2011SH downwind bearings Overheating\"."
      },
      {
        "kind": "inference",
        "text": "This directly satisfies rule_hs_downwind_bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 304,
        "line_end": 305,
        "excerpt": "2 HS\u2011SH downwind bearings Overheating"
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "Damage to IMS\u2011SH upwind and downwind bearings (assembly damage, dents, scuffing) is documented, supporting the rule that sensor AN6 (mounted on IMS\u2011SH) can detect bearing damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #4 and #5 describe IMS\u2011SH upwind bearing and downwind bearings with assembly damage, scuffing, dents."
      },
      {
        "kind": "condition_check",
        "text": "Sensor AN6 is located on IMS\u2011SH (radial) per Table\u202f3."
      },
      {
        "kind": "inference",
        "text": "Thus AN6 can capture the bearing damage indicated by rule_ims_bearing_an6."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 306,
        "line_end": 308,
        "excerpt": "4 IMS\u2011SH upwind bearing Assembly damage, scuffing, dents\\n5 IMS\u2011SH downwind bearings Assembly damage, dents"
      }
    ]
  },
  "rule_planetary_ring_sun": {
    "summary": "Scuffing, polishing wear, and fretting corrosion were observed on the annulus/ring gear and sun pinion, aligning with the rule for planetary ring/sun damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #6 lists \"Annulus/ring gear, or sun pinion Scuffing and polishing, fretting corrosion\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes correspond to t
```

## File: `sources_bibliography.json`

_The source document provides explicit descriptions of bearing and gear damage mechanisms (e.g., creep, unbalance, false brinelling, spalling, polishing wear, fretting corrosion, etching, electrical erosion) with associated symptoms and corrective actions. These facts were used to add new failure modes (etching, creep), update bibliography, and supply rule‑specific reasoning citations linking observed conditions to the existing hypothesis rules._

### merge `sources` (+ ['bearing_damage_and_failure_analysis'])

**Before:**
```json
{
  "nrel_grc_benchmark": {
    "title": "NREL Gearbox Reliability Collaborative (GRC) Benchmark Datasets",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2011,
    "type": "dataset",
    "url": "https://www.nrel.gov/wind/nwtc/gears-datasets.html",
    "notes": "Healthy (H1\u2013H10) and damaged (D1\u2013D10) dynamometer recordings; Table 5 damage inventory."
  },
  "nrel_failure_analysis_sr5000": {
    "title": "Gearbox Reliability Collaborative Failure Analysis Report",
    "report_id": "NREL/SR-5000-53062",
    "authors": [
      "Sheng, S.",
      "Link, H.",
      "LaCava, W.",
      "van Dam, J.",
      "McNiff, B.",
      "Schmidt, M.",
      "Fingersh, L.J."
    ],
    "year": 2011,
    "type": "report",
    "url": "https://www.nrel.gov/docs/fy11osti/53062.pdf",
    "notes": "Teardown findings, failure modes, and vibration detectability for GRC gearbox."
  },
  "nrel_round_robin": {
    "title": "NREL GRC Vibration Analysis Round Robin",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2013,
    "type": "study",
    "notes": "Analyst consensus on weak IMS gear signatures; envelope bearing peaks on AN6 (Figures 4.7\u20134.8); trend analysis guidance."
  },
  "internal_hypothesis_rules": {
    "title": "Gearbox Analyst POC \u2014 Hypothesis Rule Engineering",
    "authors": [
      "MI Onyx POC"
    ],
    "year": 2024,
    "type": "internal",
    "notes": "Rule weights and disambiguation matrix derived from NREL references and signal-processing validation on D1\u2013D10."
  },
  "NREL_GRC_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "B. McNiff",
      "W. LaCava",
      "H. Link"
    ],
    "year": 2012,
    "type": "conference paper",
    "url": "http://www.osti.gov/bridge",
    "notes": "Presented at the 2012 Leuven Conference on Noise and Vibration Engineering"
  },
  "bearing_damage_analysis_2026": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": "Comprehensive SKF publication covering bearing failure mechanisms, inspection, troubleshooting and ISO classification."
  },
  "ISO_20816_1_2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO_20816-2_2017": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings and rated speeds of 1\u202f500 r/min, 1\u202f800 r/min, 3\u202f000 r/min and 3\u202f600 r/min",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "notes": "First edition 2022\u201110; replaces ISO 7919\u20113 and ISO 10816\u20113"
  },
  "ISO_20816_4_2018": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibrations \u2014 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [],
    "year": 2018,
    "type": "standard",
    "url": null,
    "notes": "Provides evaluation zones (A\u2011D) for RMS vibration of non\u2011rotating parts and shaft\u2011relative vibration, defines ALARM/TRIP limits, and introduces the \u201ctrip multiplier\u201d for transient operation."
  },
  "ISO_20816-9_2020": {
    "title":
```

**After (proposed):**
```json
{
  "nrel_grc_benchmark": {
    "title": "NREL Gearbox Reliability Collaborative (GRC) Benchmark Datasets",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2011,
    "type": "dataset",
    "url": "https://www.nrel.gov/wind/nwtc/gears-datasets.html",
    "notes": "Healthy (H1\u2013H10) and damaged (D1\u2013D10) dynamometer recordings; Table 5 damage inventory."
  },
  "nrel_failure_analysis_sr5000": {
    "title": "Gearbox Reliability Collaborative Failure Analysis Report",
    "report_id": "NREL/SR-5000-53062",
    "authors": [
      "Sheng, S.",
      "Link, H.",
      "LaCava, W.",
      "van Dam, J.",
      "McNiff, B.",
      "Schmidt, M.",
      "Fingersh, L.J."
    ],
    "year": 2011,
    "type": "report",
    "url": "https://www.nrel.gov/docs/fy11osti/53062.pdf",
    "notes": "Teardown findings, failure modes, and vibration detectability for GRC gearbox."
  },
  "nrel_round_robin": {
    "title": "NREL GRC Vibration Analysis Round Robin",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2013,
    "type": "study",
    "notes": "Analyst consensus on weak IMS gear signatures; envelope bearing peaks on AN6 (Figures 4.7\u20134.8); trend analysis guidance."
  },
  "internal_hypothesis_rules": {
    "title": "Gearbox Analyst POC \u2014 Hypothesis Rule Engineering",
    "authors": [
      "MI Onyx POC"
    ],
    "year": 2024,
    "type": "internal",
    "notes": "Rule weights and disambiguation matrix derived from NREL references and signal-processing validation on D1\u2013D10."
  },
  "NREL_GRC_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "B. McNiff",
      "W. LaCava",
      "H. Link"
    ],
    "year": 2012,
    "type": "conference paper",
    "url": "http://www.osti.gov/bridge",
    "notes": "Presented at the 2012 Leuven Conference on Noise and Vibration Engineering"
  },
  "bearing_damage_analysis_2026": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2020,
    "type": "report",
    "url": null,
    "notes": "Source document used for extracting failure mode information."
  },
  "ISO_20816_1_2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO_20816-2_2017": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings and rated speeds of 1\u202f500 r/min, 1\u202f800 r/min, 3\u202f000 r/min and 3\u202f600 r/min",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "notes": "First edition 2022\u201110; replaces ISO 7919\u20113 and ISO 10816\u20113"
  },
  "ISO_20816_4_2018": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibrations \u2014 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [],
    "year": 2018,
    "type": "standard",
    "url": null,
    "notes": "Provides evaluation zones (A\u2011D) for RMS vibration of non\u2011rotating parts and shaft\u2011relative vibration, defines ALARM/TRIP limits, and introduces the \u201ctrip multiplier\u201d for transient operation."
  },
  "ISO_20816-9_2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluatio
```

## File: `gear_failures.json`

_The source document provides explicit descriptions of bearing and gear damage mechanisms (e.g., creep, unbalance, false brinelling, spalling, polishing wear, fretting corrosion, etching, electrical erosion) with associated symptoms and corrective actions. These facts were used to add new failure modes (etching, creep), update bibliography, and supply rule‑specific reasoning citations linking observed conditions to the existing hypothesis rules._

### merge `failure_modes` (+ ['etching', 'creep'])

**Before:**
```json
{
  "scuffing": {
    "id": "scuffing",
    "name": "Scuffing",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_1",
      "damage_3",
      "damage_4",
      "damage_6"
    ],
    "description": "Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.",
    "causes": [
      "Oil starvation",
      "High contact stress",
      "Assembly damage",
      "Loss-of-oil events"
    ],
    "progression": "Localized scoring \u2192 widespread scuffing \u2192 elevated GMF harmonics and sidebands \u2192 secondary bearing damage",
    "vibration_indicators": {
      "time_domain": [
        "Elevated RMS at affected stage sensors",
        "Increased crest factor"
      ],
      "frequency_domain": [
        "GMF harmonics (1x, 2x, 3x) elevated",
        "Sidebands around GMF spaced at shaft frequency",
        "SER > 1.0; severe scuffing SER > 3.0 at HSS GMF (NREL Ch.3)"
      ],
      "features": [
        "FM0 elevated",
        "Sideband Index elevated",
        "Sideband Level Factor elevated"
      ]
    },
    "gmf_targets": {
      "planetary_stage": {
        "hz_at_1800": 36.45,
        "harmonics": [
          72.9,
          109.35
        ]
      },
      "intermediate_stage": {
        "hz_at_1800": 172.5
      },
      "high_speed_stage": {
        "hz_at_1800": 660.0,
        "harmonics": [
          1320,
          1980
        ]
      }
    },
    "recommended_analyses": [
      "fft",
      "gear_mesh_frequency",
      "sideband_analysis",
      "band_energy",
      "baseline_comparison"
    ],
    "primary_sensors": {
      "high_speed_stage": [
        "AN7"
      ],
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4",
        "AN10"
      ]
    },
    "recommended_actions": [
      "Inspect lubrication system",
      "Schedule borescope or teardown of affected stage",
      "Compare trend to healthy baseline"
    ]
  },
  "fretting_corrosion": {
    "id": "fretting_corrosion",
    "name": "Fretting Corrosion",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6",
      "damage_7"
    ],
    "description": "Micro-welding and oxidation at contacting surfaces under low amplitude oscillation; confirmed on IMS gear set, ring/sun, and planet carrier bearing.",
    "causes": [
      "Micro-motion at fits",
      "Vibration-induced fretting",
      "Assembly tolerances"
    ],
    "progression": "Gradual surface degradation \u2192 rising broadband energy \u2192 subtle GMF sideband growth over time",
    "vibration_indicators": {
      "time_domain": [
        "Gradual RMS increase",
        "Kurtosis may remain near normal early"
      ],
      "frequency_domain": [
        "Subtle GMF sideband growth",
        "Trending band energy increase",
        "Planetary: elevated kurtosis on filtered 8-18 kHz band (AN3/AN4) in some test cases"
      ]
    },
    "recommended_analyses": [
      "trend_analysis",
      "baseline_comparison",
      "fft",
      "band_energy",
      "envelope_analysis"
    ],
    "primary_sensors": {
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4"
      ],
      "planet_carrier": [
        "AN10"
      ]
    },
    "recommended_actions": [
      "Monitor trend over multiple recordings",
      "Inspect planet carrier and ring gear interfaces"
    ]
  },
  "polishing_wear": {
    "id": "polishing_wear",
    "name": "Polishing Wear",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6"
    ],
    "description": "Smooth wear of tooth surfaces; associated with distributed gear wear rather than discrete tooth faults.",
    "causes": [
      "Normal wear under load",
      "Contaminated lubricant",
      "Extended operation"
    ],
    
```

**After (proposed):**
```json
{
  "scuffing": {
    "id": "scuffing",
    "name": "Scuffing",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_1",
      "damage_3",
      "damage_4",
      "damage_6"
    ],
    "description": "Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.",
    "causes": [
      "Oil starvation",
      "High contact stress",
      "Assembly damage",
      "Loss-of-oil events"
    ],
    "progression": "Localized scoring \u2192 widespread scuffing \u2192 elevated GMF harmonics and sidebands \u2192 secondary bearing damage",
    "vibration_indicators": {
      "time_domain": [
        "Elevated RMS at affected stage sensors",
        "Increased crest factor"
      ],
      "frequency_domain": [
        "GMF harmonics (1x, 2x, 3x) elevated",
        "Sidebands around GMF spaced at shaft frequency",
        "SER > 1.0; severe scuffing SER > 3.0 at HSS GMF (NREL Ch.3)"
      ],
      "features": [
        "FM0 elevated",
        "Sideband Index elevated",
        "Sideband Level Factor elevated"
      ]
    },
    "gmf_targets": {
      "planetary_stage": {
        "hz_at_1800": 36.45,
        "harmonics": [
          72.9,
          109.35
        ]
      },
      "intermediate_stage": {
        "hz_at_1800": 172.5
      },
      "high_speed_stage": {
        "hz_at_1800": 660.0,
        "harmonics": [
          1320,
          1980
        ]
      }
    },
    "recommended_analyses": [
      "fft",
      "gear_mesh_frequency",
      "sideband_analysis",
      "band_energy",
      "baseline_comparison"
    ],
    "primary_sensors": {
      "high_speed_stage": [
        "AN7"
      ],
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4",
        "AN10"
      ]
    },
    "recommended_actions": [
      "Inspect lubrication system",
      "Schedule borescope or teardown of affected stage",
      "Compare trend to healthy baseline"
    ]
  },
  "fretting_corrosion": {
    "id": "fretting_corrosion",
    "name": "Fretting Corrosion",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6",
      "damage_7"
    ],
    "description": "Micro-welding and oxidation at contacting surfaces under low amplitude oscillation; confirmed on IMS gear set, ring/sun, and planet carrier bearing.",
    "causes": [
      "Micro-motion at fits",
      "Vibration-induced fretting",
      "Assembly tolerances"
    ],
    "progression": "Gradual surface degradation \u2192 rising broadband energy \u2192 subtle GMF sideband growth over time",
    "vibration_indicators": {
      "time_domain": [
        "Gradual RMS increase",
        "Kurtosis may remain near normal early"
      ],
      "frequency_domain": [
        "Subtle GMF sideband growth",
        "Trending band energy increase",
        "Planetary: elevated kurtosis on filtered 8-18 kHz band (AN3/AN4) in some test cases"
      ]
    },
    "recommended_analyses": [
      "trend_analysis",
      "baseline_comparison",
      "fft",
      "band_energy",
      "envelope_analysis"
    ],
    "primary_sensors": {
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4"
      ],
      "planet_carrier": [
        "AN10"
      ]
    },
    "recommended_actions": [
      "Monitor trend over multiple recordings",
      "Inspect planet carrier and ring gear interfaces"
    ]
  },
  "polishing_wear": {
    "id": "polishing_wear",
    "name": "Polishing Wear",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6"
    ],
    "description": "Smooth wear of tooth surfaces; associated with distributed gear wear rather than discrete tooth faults.",
    "causes": [
      "Normal wear under load",
      "Contaminated lubricant",
      "Extended operation"
    ],
    
```

## File: `reasoning.json`

_The source document provides explicit descriptions of bearing and gear damage mechanisms (e.g., creep, unbalance, false brinelling, spalling, polishing wear, fretting corrosion, etching, electrical erosion) with associated symptoms and corrective actions. These facts were used to add new failure modes (etching, creep), update bibliography, and supply rule‑specific reasoning citations linking observed conditions to the existing hypothesis rules._

### merge `chains` (+ ['rule_hss_scuffing', 'rule_ims_gear_damage', 'rule_hs_downwind_bearing', 'rule_ims_bearing_an6', 'rule_planetary_ring_sun', 'rule_planet_carrier_bearing', 'rule_misalignment', 'rule_imbalance', 'rule_non_torque_loads', 'rule_bearing_false_brinnelling', 'rule_bearing_electrical_erosion', 'rule_iso_zone_exceedance', 'rule_modulation_sidebands_gear'])

**Before:**
```json
{
  "rule_hss_scuffing": {
    "summary": "If gmf_660_hz_harmonics_elevated; SER on AN7, conclude scuffing on hs st gear set (rule `rule_hss_scuffing`). SER > 3.0 and multiple GMF harmonics favor scuffing over polishing",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN7 using analyses: gear_mesh_frequency, sideband_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_660_hz_harmonics_elevated; SER."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank scuffing on hs st gear set at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "If gmf_172_5_hz_energy_elevated on AN6, conclude fretting corrosion, scuffing, polishing wear on ims st gear set (rule `rule_ims_gear_damage`). NREL round robin: ISGM damage signatures weak in vibration; trend and baseline critical",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: fft, band_energy, trend_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_172_5_hz_energy_elevated."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank fretting corrosion, scuffing, polishing wear on ims st gear set at confidence `medium`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_round_robin",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "If BPFI_or_BPFO_peak on AN9, conclude overheating, bearing damage, dents on hs sh downwind bearings (rule `rule_hs_downwind_bearing`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN9 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_or_BPFO_peak."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank overheating, bearing damage, dents on hs sh downwind bearings at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "If BPFI_peak on AN6, conclude assembly damage, dents, bearing damage on ims sh bearings (rule `rule_ims_bearing_an6`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_peak."
      }
```

**After (proposed):**
```json
{
  "rule_hss_scuffing": {
    "summary": "The damaged gearbox exhibited scuffing on the high\u2011speed stage gear set, matching the hypothesis rule for HS\u2011ST gear scuffing.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 lists damage #1 as \"HS\u2011ST gear set Scuffing\"."
      },
      {
        "kind": "inference",
        "text": "Therefore the condition aligns with rule_hss_scuffing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 302,
        "line_end": 304,
        "excerpt": "Damage # Component Mode\\n1 HS\u2011ST gear set Scuffing"
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "The IMS\u2011ST gear set showed multiple damage mechanisms (fretting corrosion, scuffing, polishing wear) as recorded in Table\u202f5, supporting the rule for IMS gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #3 lists \"IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes map to the rule's listed failure_mode array."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 305,
        "line_end": 306,
        "excerpt": "3 IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear"
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "Overheating was observed on the high\u2011speed shaft downwind bearings, matching the rule for HS\u2011SH downwind bearing overheating.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #2 records \"HS\u2011SH downwind bearings Overheating\"."
      },
      {
        "kind": "inference",
        "text": "This directly satisfies rule_hs_downwind_bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 304,
        "line_end": 305,
        "excerpt": "2 HS\u2011SH downwind bearings Overheating"
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "Damage to IMS\u2011SH upwind and downwind bearings (assembly damage, dents, scuffing) is documented, supporting the rule that sensor AN6 (mounted on IMS\u2011SH) can detect bearing damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #4 and #5 describe IMS\u2011SH upwind bearing and downwind bearings with assembly damage, scuffing, dents."
      },
      {
        "kind": "condition_check",
        "text": "Sensor AN6 is located on IMS\u2011SH (radial) per Table\u202f3."
      },
      {
        "kind": "inference",
        "text": "Thus AN6 can capture the bearing damage indicated by rule_ims_bearing_an6."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 306,
        "line_end": 308,
        "excerpt": "4 IMS\u2011SH upwind bearing Assembly damage, scuffing, dents\\n5 IMS\u2011SH downwind bearings Assembly damage, dents"
      }
    ]
  },
  "rule_planetary_ring_sun": {
    "summary": "Scuffing, polishing wear, and fretting corrosion were observed on the annulus/ring gear and sun pinion, aligning with the rule for planetary ring/sun damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #6 lists \"Annulus/ring gear, or sun pinion Scuffing and polishing, fretting corrosion\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes correspond to t
```

## File: `sources_bibliography.json`

_The added failure mode (forced fracture) and the reasoning for each hypothesis rule are directly supported by the detailed descriptions of bearing damage mechanisms, causes, and remedial actions found in the source document (e.g., abrasive wear L3156‑L3165, forced fracture L2980‑L2986, misalignment L3097‑L3099, false brinelling L3289‑L3291, current leakage erosion L3328‑L3334)._

### merge `sources` (+ ['bearing_damage_and_failure_analysis_2020'])

**Before:**
```json
{
  "nrel_grc_benchmark": {
    "title": "NREL Gearbox Reliability Collaborative (GRC) Benchmark Datasets",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2011,
    "type": "dataset",
    "url": "https://www.nrel.gov/wind/nwtc/gears-datasets.html",
    "notes": "Healthy (H1\u2013H10) and damaged (D1\u2013D10) dynamometer recordings; Table 5 damage inventory."
  },
  "nrel_failure_analysis_sr5000": {
    "title": "Gearbox Reliability Collaborative Failure Analysis Report",
    "report_id": "NREL/SR-5000-53062",
    "authors": [
      "Sheng, S.",
      "Link, H.",
      "LaCava, W.",
      "van Dam, J.",
      "McNiff, B.",
      "Schmidt, M.",
      "Fingersh, L.J."
    ],
    "year": 2011,
    "type": "report",
    "url": "https://www.nrel.gov/docs/fy11osti/53062.pdf",
    "notes": "Teardown findings, failure modes, and vibration detectability for GRC gearbox."
  },
  "nrel_round_robin": {
    "title": "NREL GRC Vibration Analysis Round Robin",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2013,
    "type": "study",
    "notes": "Analyst consensus on weak IMS gear signatures; envelope bearing peaks on AN6 (Figures 4.7\u20134.8); trend analysis guidance."
  },
  "internal_hypothesis_rules": {
    "title": "Gearbox Analyst POC \u2014 Hypothesis Rule Engineering",
    "authors": [
      "MI Onyx POC"
    ],
    "year": 2024,
    "type": "internal",
    "notes": "Rule weights and disambiguation matrix derived from NREL references and signal-processing validation on D1\u2013D10."
  },
  "NREL_GRC_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "B. McNiff",
      "W. LaCava",
      "H. Link"
    ],
    "year": 2012,
    "type": "conference paper",
    "url": "http://www.osti.gov/bridge",
    "notes": "Presented at the 2012 Leuven Conference on Noise and Vibration Engineering"
  },
  "bearing_damage_analysis_2026": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": "Comprehensive SKF publication covering bearing failure mechanisms, inspection, troubleshooting and ISO classification."
  },
  "ISO_20816_1_2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO_20816-2_2017": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings and rated speeds of 1\u202f500 r/min, 1\u202f800 r/min, 3\u202f000 r/min and 3\u202f600 r/min",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "notes": "First edition 2022\u201110; replaces ISO 7919\u20113 and ISO 10816\u20113"
  },
  "ISO_20816_4_2018": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibrations \u2014 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [],
    "year": 2018,
    "type": "standard",
    "url": null,
    "notes": "Provides evaluation zones (A\u2011D) for RMS vibration of non\u2011rotating parts and shaft\u2011relative vibration, defines ALARM/TRIP limits, and introduces the \u201ctrip multiplier\u201d for transient operation."
  },
  "ISO_20816-9_2020": {
    "title":
```

**After (proposed):**
```json
{
  "nrel_grc_benchmark": {
    "title": "NREL Gearbox Reliability Collaborative (GRC) Benchmark Datasets",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2011,
    "type": "dataset",
    "url": "https://www.nrel.gov/wind/nwtc/gears-datasets.html",
    "notes": "Healthy (H1\u2013H10) and damaged (D1\u2013D10) dynamometer recordings; Table 5 damage inventory."
  },
  "nrel_failure_analysis_sr5000": {
    "title": "Gearbox Reliability Collaborative Failure Analysis Report",
    "report_id": "NREL/SR-5000-53062",
    "authors": [
      "Sheng, S.",
      "Link, H.",
      "LaCava, W.",
      "van Dam, J.",
      "McNiff, B.",
      "Schmidt, M.",
      "Fingersh, L.J."
    ],
    "year": 2011,
    "type": "report",
    "url": "https://www.nrel.gov/docs/fy11osti/53062.pdf",
    "notes": "Teardown findings, failure modes, and vibration detectability for GRC gearbox."
  },
  "nrel_round_robin": {
    "title": "NREL GRC Vibration Analysis Round Robin",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2013,
    "type": "study",
    "notes": "Analyst consensus on weak IMS gear signatures; envelope bearing peaks on AN6 (Figures 4.7\u20134.8); trend analysis guidance."
  },
  "internal_hypothesis_rules": {
    "title": "Gearbox Analyst POC \u2014 Hypothesis Rule Engineering",
    "authors": [
      "MI Onyx POC"
    ],
    "year": 2024,
    "type": "internal",
    "notes": "Rule weights and disambiguation matrix derived from NREL references and signal-processing validation on D1\u2013D10."
  },
  "NREL_GRC_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "B. McNiff",
      "W. LaCava",
      "H. Link"
    ],
    "year": 2012,
    "type": "conference paper",
    "url": "http://www.osti.gov/bridge",
    "notes": "Presented at the 2012 Leuven Conference on Noise and Vibration Engineering"
  },
  "bearing_damage_analysis_2026": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2020,
    "type": "report",
    "url": null,
    "notes": "Source document used for extracting failure mode information."
  },
  "ISO_20816_1_2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO_20816-2_2017": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings and rated speeds of 1\u202f500 r/min, 1\u202f800 r/min, 3\u202f000 r/min and 3\u202f600 r/min",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "notes": "First edition 2022\u201110; replaces ISO 7919\u20113 and ISO 10816\u20113"
  },
  "ISO_20816_4_2018": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibrations \u2014 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [],
    "year": 2018,
    "type": "standard",
    "url": null,
    "notes": "Provides evaluation zones (A\u2011D) for RMS vibration of non\u2011rotating parts and shaft\u2011relative vibration, defines ALARM/TRIP limits, and introduces the \u201ctrip multiplier\u201d for transient operation."
  },
  "ISO_20816-9_2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluatio
```

## File: `gear_failures.json`

_The added failure mode (forced fracture) and the reasoning for each hypothesis rule are directly supported by the detailed descriptions of bearing damage mechanisms, causes, and remedial actions found in the source document (e.g., abrasive wear L3156‑L3165, forced fracture L2980‑L2986, misalignment L3097‑L3099, false brinelling L3289‑L3291, current leakage erosion L3328‑L3334)._

### merge `failure_modes` (+ ['forced_fracture'])

**Before:**
```json
{
  "scuffing": {
    "id": "scuffing",
    "name": "Scuffing",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_1",
      "damage_3",
      "damage_4",
      "damage_6"
    ],
    "description": "Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.",
    "causes": [
      "Oil starvation",
      "High contact stress",
      "Assembly damage",
      "Loss-of-oil events"
    ],
    "progression": "Localized scoring \u2192 widespread scuffing \u2192 elevated GMF harmonics and sidebands \u2192 secondary bearing damage",
    "vibration_indicators": {
      "time_domain": [
        "Elevated RMS at affected stage sensors",
        "Increased crest factor"
      ],
      "frequency_domain": [
        "GMF harmonics (1x, 2x, 3x) elevated",
        "Sidebands around GMF spaced at shaft frequency",
        "SER > 1.0; severe scuffing SER > 3.0 at HSS GMF (NREL Ch.3)"
      ],
      "features": [
        "FM0 elevated",
        "Sideband Index elevated",
        "Sideband Level Factor elevated"
      ]
    },
    "gmf_targets": {
      "planetary_stage": {
        "hz_at_1800": 36.45,
        "harmonics": [
          72.9,
          109.35
        ]
      },
      "intermediate_stage": {
        "hz_at_1800": 172.5
      },
      "high_speed_stage": {
        "hz_at_1800": 660.0,
        "harmonics": [
          1320,
          1980
        ]
      }
    },
    "recommended_analyses": [
      "fft",
      "gear_mesh_frequency",
      "sideband_analysis",
      "band_energy",
      "baseline_comparison"
    ],
    "primary_sensors": {
      "high_speed_stage": [
        "AN7"
      ],
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4",
        "AN10"
      ]
    },
    "recommended_actions": [
      "Inspect lubrication system",
      "Schedule borescope or teardown of affected stage",
      "Compare trend to healthy baseline"
    ]
  },
  "fretting_corrosion": {
    "id": "fretting_corrosion",
    "name": "Fretting Corrosion",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6",
      "damage_7"
    ],
    "description": "Micro-welding and oxidation at contacting surfaces under low amplitude oscillation; confirmed on IMS gear set, ring/sun, and planet carrier bearing.",
    "causes": [
      "Micro-motion at fits",
      "Vibration-induced fretting",
      "Assembly tolerances"
    ],
    "progression": "Gradual surface degradation \u2192 rising broadband energy \u2192 subtle GMF sideband growth over time",
    "vibration_indicators": {
      "time_domain": [
        "Gradual RMS increase",
        "Kurtosis may remain near normal early"
      ],
      "frequency_domain": [
        "Subtle GMF sideband growth",
        "Trending band energy increase",
        "Planetary: elevated kurtosis on filtered 8-18 kHz band (AN3/AN4) in some test cases"
      ]
    },
    "recommended_analyses": [
      "trend_analysis",
      "baseline_comparison",
      "fft",
      "band_energy",
      "envelope_analysis"
    ],
    "primary_sensors": {
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4"
      ],
      "planet_carrier": [
        "AN10"
      ]
    },
    "recommended_actions": [
      "Monitor trend over multiple recordings",
      "Inspect planet carrier and ring gear interfaces"
    ]
  },
  "polishing_wear": {
    "id": "polishing_wear",
    "name": "Polishing Wear",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6"
    ],
    "description": "Smooth wear of tooth surfaces; associated with distributed gear wear rather than discrete tooth faults.",
    "causes": [
      "Normal wear under load",
      "Contaminated lubricant",
      "Extended operation"
    ],
    
```

**After (proposed):**
```json
{
  "scuffing": {
    "id": "scuffing",
    "name": "Scuffing",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_1",
      "damage_3",
      "damage_4",
      "damage_6"
    ],
    "description": "Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.",
    "causes": [
      "Oil starvation",
      "High contact stress",
      "Assembly damage",
      "Loss-of-oil events"
    ],
    "progression": "Localized scoring \u2192 widespread scuffing \u2192 elevated GMF harmonics and sidebands \u2192 secondary bearing damage",
    "vibration_indicators": {
      "time_domain": [
        "Elevated RMS at affected stage sensors",
        "Increased crest factor"
      ],
      "frequency_domain": [
        "GMF harmonics (1x, 2x, 3x) elevated",
        "Sidebands around GMF spaced at shaft frequency",
        "SER > 1.0; severe scuffing SER > 3.0 at HSS GMF (NREL Ch.3)"
      ],
      "features": [
        "FM0 elevated",
        "Sideband Index elevated",
        "Sideband Level Factor elevated"
      ]
    },
    "gmf_targets": {
      "planetary_stage": {
        "hz_at_1800": 36.45,
        "harmonics": [
          72.9,
          109.35
        ]
      },
      "intermediate_stage": {
        "hz_at_1800": 172.5
      },
      "high_speed_stage": {
        "hz_at_1800": 660.0,
        "harmonics": [
          1320,
          1980
        ]
      }
    },
    "recommended_analyses": [
      "fft",
      "gear_mesh_frequency",
      "sideband_analysis",
      "band_energy",
      "baseline_comparison"
    ],
    "primary_sensors": {
      "high_speed_stage": [
        "AN7"
      ],
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4",
        "AN10"
      ]
    },
    "recommended_actions": [
      "Inspect lubrication system",
      "Schedule borescope or teardown of affected stage",
      "Compare trend to healthy baseline"
    ]
  },
  "fretting_corrosion": {
    "id": "fretting_corrosion",
    "name": "Fretting Corrosion",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6",
      "damage_7"
    ],
    "description": "Micro-welding and oxidation at contacting surfaces under low amplitude oscillation; confirmed on IMS gear set, ring/sun, and planet carrier bearing.",
    "causes": [
      "Micro-motion at fits",
      "Vibration-induced fretting",
      "Assembly tolerances"
    ],
    "progression": "Gradual surface degradation \u2192 rising broadband energy \u2192 subtle GMF sideband growth over time",
    "vibration_indicators": {
      "time_domain": [
        "Gradual RMS increase",
        "Kurtosis may remain near normal early"
      ],
      "frequency_domain": [
        "Subtle GMF sideband growth",
        "Trending band energy increase",
        "Planetary: elevated kurtosis on filtered 8-18 kHz band (AN3/AN4) in some test cases"
      ]
    },
    "recommended_analyses": [
      "trend_analysis",
      "baseline_comparison",
      "fft",
      "band_energy",
      "envelope_analysis"
    ],
    "primary_sensors": {
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4"
      ],
      "planet_carrier": [
        "AN10"
      ]
    },
    "recommended_actions": [
      "Monitor trend over multiple recordings",
      "Inspect planet carrier and ring gear interfaces"
    ]
  },
  "polishing_wear": {
    "id": "polishing_wear",
    "name": "Polishing Wear",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6"
    ],
    "description": "Smooth wear of tooth surfaces; associated with distributed gear wear rather than discrete tooth faults.",
    "causes": [
      "Normal wear under load",
      "Contaminated lubricant",
      "Extended operation"
    ],
    
```

## File: `reasoning.json`

_The added failure mode (forced fracture) and the reasoning for each hypothesis rule are directly supported by the detailed descriptions of bearing damage mechanisms, causes, and remedial actions found in the source document (e.g., abrasive wear L3156‑L3165, forced fracture L2980‑L2986, misalignment L3097‑L3099, false brinelling L3289‑L3291, current leakage erosion L3328‑L3334)._

### merge `chains` (+ ['rule_hss_scuffing', 'rule_ims_gear_damage', 'rule_hs_downwind_bearing', 'rule_ims_bearing_an6', 'rule_planetary_ring_sun', 'rule_planet_carrier_bearing', 'rule_misalignment', 'rule_imbalance', 'rule_non_torque_loads', 'rule_bearing_false_brinnelling', 'rule_bearing_electrical_erosion', 'rule_iso_zone_exceedance', 'rule_modulation_sidebands_gear'])

**Before:**
```json
{
  "rule_hss_scuffing": {
    "summary": "If gmf_660_hz_harmonics_elevated; SER on AN7, conclude scuffing on hs st gear set (rule `rule_hss_scuffing`). SER > 3.0 and multiple GMF harmonics favor scuffing over polishing",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN7 using analyses: gear_mesh_frequency, sideband_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_660_hz_harmonics_elevated; SER."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank scuffing on hs st gear set at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "If gmf_172_5_hz_energy_elevated on AN6, conclude fretting corrosion, scuffing, polishing wear on ims st gear set (rule `rule_ims_gear_damage`). NREL round robin: ISGM damage signatures weak in vibration; trend and baseline critical",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: fft, band_energy, trend_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_172_5_hz_energy_elevated."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank fretting corrosion, scuffing, polishing wear on ims st gear set at confidence `medium`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_round_robin",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "If BPFI_or_BPFO_peak on AN9, conclude overheating, bearing damage, dents on hs sh downwind bearings (rule `rule_hs_downwind_bearing`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN9 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_or_BPFO_peak."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank overheating, bearing damage, dents on hs sh downwind bearings at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "If BPFI_peak on AN6, conclude assembly damage, dents, bearing damage on ims sh bearings (rule `rule_ims_bearing_an6`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_peak."
      }
```

**After (proposed):**
```json
{
  "rule_hss_scuffing": {
    "summary": "The damaged gearbox exhibited scuffing on the high\u2011speed stage gear set, matching the hypothesis rule for HS\u2011ST gear scuffing.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 lists damage #1 as \"HS\u2011ST gear set Scuffing\"."
      },
      {
        "kind": "inference",
        "text": "Therefore the condition aligns with rule_hss_scuffing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 302,
        "line_end": 304,
        "excerpt": "Damage # Component Mode\\n1 HS\u2011ST gear set Scuffing"
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "The IMS\u2011ST gear set showed multiple damage mechanisms (fretting corrosion, scuffing, polishing wear) as recorded in Table\u202f5, supporting the rule for IMS gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #3 lists \"IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes map to the rule's listed failure_mode array."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 305,
        "line_end": 306,
        "excerpt": "3 IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear"
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "Overheating was observed on the high\u2011speed shaft downwind bearings, matching the rule for HS\u2011SH downwind bearing overheating.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #2 records \"HS\u2011SH downwind bearings Overheating\"."
      },
      {
        "kind": "inference",
        "text": "This directly satisfies rule_hs_downwind_bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 304,
        "line_end": 305,
        "excerpt": "2 HS\u2011SH downwind bearings Overheating"
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "Damage to IMS\u2011SH upwind and downwind bearings (assembly damage, dents, scuffing) is documented, supporting the rule that sensor AN6 (mounted on IMS\u2011SH) can detect bearing damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #4 and #5 describe IMS\u2011SH upwind bearing and downwind bearings with assembly damage, scuffing, dents."
      },
      {
        "kind": "condition_check",
        "text": "Sensor AN6 is located on IMS\u2011SH (radial) per Table\u202f3."
      },
      {
        "kind": "inference",
        "text": "Thus AN6 can capture the bearing damage indicated by rule_ims_bearing_an6."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 306,
        "line_end": 308,
        "excerpt": "4 IMS\u2011SH upwind bearing Assembly damage, scuffing, dents\\n5 IMS\u2011SH downwind bearings Assembly damage, dents"
      }
    ]
  },
  "rule_planetary_ring_sun": {
    "summary": "Scuffing, polishing wear, and fretting corrosion were observed on the annulus/ring gear and sun pinion, aligning with the rule for planetary ring/sun damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #6 lists \"Annulus/ring gear, or sun pinion Scuffing and polishing, fretting corrosion\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes correspond to t
```

## File: `gear_failures.json`

_The added failure mode entries and reasoning for each hypothesis rule are directly derived from the glossary definitions in the source document (lines L4632‑L4839). These definitions provide the factual basis for expanding the knowledge base and for supporting the existing hypothesis rules with concrete evidence citations._

### merge `failure_modes` (+ ['peeling', 'pitting', 'plastic_deformation', 'ploughing', 'premature_fatigue', 'press_fit', 'primary_iso_failure_mode', 'rehardening', 'residual_stress', 'rolling_element_spacing', 'rolling_contact_fatigue', 'running_in', 'rust', 'scoring', 'scratching', 'seizing', 'skidding', 'smearing', 'smoothing', 'spalling', 'subsurface_initiated_fatigue', 'surface_distress', 'surface_initiated_fatigue', 'thermal_cracking', 'true_brinelling', 'transition_fit', 'washboarding', 'wear', 'white_etching_cracks'])

**Before:**
```json
{
  "scuffing": {
    "id": "scuffing",
    "name": "Scuffing",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_1",
      "damage_3",
      "damage_4",
      "damage_6"
    ],
    "description": "Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.",
    "causes": [
      "Oil starvation",
      "High contact stress",
      "Assembly damage",
      "Loss-of-oil events"
    ],
    "progression": "Localized scoring \u2192 widespread scuffing \u2192 elevated GMF harmonics and sidebands \u2192 secondary bearing damage",
    "vibration_indicators": {
      "time_domain": [
        "Elevated RMS at affected stage sensors",
        "Increased crest factor"
      ],
      "frequency_domain": [
        "GMF harmonics (1x, 2x, 3x) elevated",
        "Sidebands around GMF spaced at shaft frequency",
        "SER > 1.0; severe scuffing SER > 3.0 at HSS GMF (NREL Ch.3)"
      ],
      "features": [
        "FM0 elevated",
        "Sideband Index elevated",
        "Sideband Level Factor elevated"
      ]
    },
    "gmf_targets": {
      "planetary_stage": {
        "hz_at_1800": 36.45,
        "harmonics": [
          72.9,
          109.35
        ]
      },
      "intermediate_stage": {
        "hz_at_1800": 172.5
      },
      "high_speed_stage": {
        "hz_at_1800": 660.0,
        "harmonics": [
          1320,
          1980
        ]
      }
    },
    "recommended_analyses": [
      "fft",
      "gear_mesh_frequency",
      "sideband_analysis",
      "band_energy",
      "baseline_comparison"
    ],
    "primary_sensors": {
      "high_speed_stage": [
        "AN7"
      ],
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4",
        "AN10"
      ]
    },
    "recommended_actions": [
      "Inspect lubrication system",
      "Schedule borescope or teardown of affected stage",
      "Compare trend to healthy baseline"
    ]
  },
  "fretting_corrosion": {
    "id": "fretting_corrosion",
    "name": "Fretting Corrosion",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6",
      "damage_7"
    ],
    "description": "Micro-welding and oxidation at contacting surfaces under low amplitude oscillation; confirmed on IMS gear set, ring/sun, and planet carrier bearing.",
    "causes": [
      "Micro-motion at fits",
      "Vibration-induced fretting",
      "Assembly tolerances"
    ],
    "progression": "Gradual surface degradation \u2192 rising broadband energy \u2192 subtle GMF sideband growth over time",
    "vibration_indicators": {
      "time_domain": [
        "Gradual RMS increase",
        "Kurtosis may remain near normal early"
      ],
      "frequency_domain": [
        "Subtle GMF sideband growth",
        "Trending band energy increase",
        "Planetary: elevated kurtosis on filtered 8-18 kHz band (AN3/AN4) in some test cases"
      ]
    },
    "recommended_analyses": [
      "trend_analysis",
      "baseline_comparison",
      "fft",
      "band_energy",
      "envelope_analysis"
    ],
    "primary_sensors": {
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4"
      ],
      "planet_carrier": [
        "AN10"
      ]
    },
    "recommended_actions": [
      "Monitor trend over multiple recordings",
      "Inspect planet carrier and ring gear interfaces"
    ]
  },
  "polishing_wear": {
    "id": "polishing_wear",
    "name": "Polishing Wear",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6"
    ],
    "description": "Smooth wear of tooth surfaces; associated with distributed gear wear rather than discrete tooth faults.",
    "causes": [
      "Normal wear under load",
      "Contaminated lubricant",
      "Extended operation"
    ],
    
```

**After (proposed):**
```json
{
  "scuffing": {
    "id": "scuffing",
    "name": "Scuffing",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_1",
      "damage_3",
      "damage_4",
      "damage_6"
    ],
    "description": "Adhesive wear from metal-to-metal contact under insufficient lubrication film; severe scuffing observed on HSS pinion per NREL round robin.",
    "causes": [
      "Oil starvation",
      "High contact stress",
      "Assembly damage",
      "Loss-of-oil events"
    ],
    "progression": "Localized scoring \u2192 widespread scuffing \u2192 elevated GMF harmonics and sidebands \u2192 secondary bearing damage",
    "vibration_indicators": {
      "time_domain": [
        "Elevated RMS at affected stage sensors",
        "Increased crest factor"
      ],
      "frequency_domain": [
        "GMF harmonics (1x, 2x, 3x) elevated",
        "Sidebands around GMF spaced at shaft frequency",
        "SER > 1.0; severe scuffing SER > 3.0 at HSS GMF (NREL Ch.3)"
      ],
      "features": [
        "FM0 elevated",
        "Sideband Index elevated",
        "Sideband Level Factor elevated"
      ]
    },
    "gmf_targets": {
      "planetary_stage": {
        "hz_at_1800": 36.45,
        "harmonics": [
          72.9,
          109.35
        ]
      },
      "intermediate_stage": {
        "hz_at_1800": 172.5
      },
      "high_speed_stage": {
        "hz_at_1800": 660.0,
        "harmonics": [
          1320,
          1980
        ]
      }
    },
    "recommended_analyses": [
      "fft",
      "gear_mesh_frequency",
      "sideband_analysis",
      "band_energy",
      "baseline_comparison"
    ],
    "primary_sensors": {
      "high_speed_stage": [
        "AN7"
      ],
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4",
        "AN10"
      ]
    },
    "recommended_actions": [
      "Inspect lubrication system",
      "Schedule borescope or teardown of affected stage",
      "Compare trend to healthy baseline"
    ]
  },
  "fretting_corrosion": {
    "id": "fretting_corrosion",
    "name": "Fretting Corrosion",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6",
      "damage_7"
    ],
    "description": "Micro-welding and oxidation at contacting surfaces under low amplitude oscillation; confirmed on IMS gear set, ring/sun, and planet carrier bearing.",
    "causes": [
      "Micro-motion at fits",
      "Vibration-induced fretting",
      "Assembly tolerances"
    ],
    "progression": "Gradual surface degradation \u2192 rising broadband energy \u2192 subtle GMF sideband growth over time",
    "vibration_indicators": {
      "time_domain": [
        "Gradual RMS increase",
        "Kurtosis may remain near normal early"
      ],
      "frequency_domain": [
        "Subtle GMF sideband growth",
        "Trending band energy increase",
        "Planetary: elevated kurtosis on filtered 8-18 kHz band (AN3/AN4) in some test cases"
      ]
    },
    "recommended_analyses": [
      "trend_analysis",
      "baseline_comparison",
      "fft",
      "band_energy",
      "envelope_analysis"
    ],
    "primary_sensors": {
      "intermediate_stage": [
        "AN6"
      ],
      "planetary_stage": [
        "AN3",
        "AN4"
      ],
      "planet_carrier": [
        "AN10"
      ]
    },
    "recommended_actions": [
      "Monitor trend over multiple recordings",
      "Inspect planet carrier and ring gear interfaces"
    ]
  },
  "polishing_wear": {
    "id": "polishing_wear",
    "name": "Polishing Wear",
    "category": "gear",
    "verified_in_dataset": true,
    "damage_locations": [
      "damage_3",
      "damage_6"
    ],
    "description": "Smooth wear of tooth surfaces; associated with distributed gear wear rather than discrete tooth faults.",
    "causes": [
      "Normal wear under load",
      "Contaminated lubricant",
      "Extended operation"
    ],
    
```

## File: `reasoning.json`

_The added failure mode entries and reasoning for each hypothesis rule are directly derived from the glossary definitions in the source document (lines L4632‑L4839). These definitions provide the factual basis for expanding the knowledge base and for supporting the existing hypothesis rules with concrete evidence citations._

### merge `chains` (+ ['rule_hss_scuffing', 'rule_ims_gear_damage', 'rule_hs_downwind_bearing', 'rule_ims_bearing_an6', 'rule_planetary_ring_sun', 'rule_planet_carrier_bearing', 'rule_misalignment', 'rule_imbalance', 'rule_non_torque_loads', 'rule_bearing_false_brinnelling', 'rule_bearing_electrical_erosion', 'rule_iso_zone_exceedance', 'rule_modulation_sidebands_gear'])

**Before:**
```json
{
  "rule_hss_scuffing": {
    "summary": "If gmf_660_hz_harmonics_elevated; SER on AN7, conclude scuffing on hs st gear set (rule `rule_hss_scuffing`). SER > 3.0 and multiple GMF harmonics favor scuffing over polishing",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN7 using analyses: gear_mesh_frequency, sideband_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_660_hz_harmonics_elevated; SER."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank scuffing on hs st gear set at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "If gmf_172_5_hz_energy_elevated on AN6, conclude fretting corrosion, scuffing, polishing wear on ims st gear set (rule `rule_ims_gear_damage`). NREL round robin: ISGM damage signatures weak in vibration; trend and baseline critical",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: fft, band_energy, trend_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_172_5_hz_energy_elevated."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank fretting corrosion, scuffing, polishing wear on ims st gear set at confidence `medium`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_round_robin",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "If BPFI_or_BPFO_peak on AN9, conclude overheating, bearing damage, dents on hs sh downwind bearings (rule `rule_hs_downwind_bearing`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN9 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_or_BPFO_peak."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank overheating, bearing damage, dents on hs sh downwind bearings at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "If BPFI_peak on AN6, conclude assembly damage, dents, bearing damage on ims sh bearings (rule `rule_ims_bearing_an6`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_peak."
      }
```

**After (proposed):**
```json
{
  "rule_hss_scuffing": {
    "summary": "The damaged gearbox exhibited scuffing on the high\u2011speed stage gear set, matching the hypothesis rule for HS\u2011ST gear scuffing.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 lists damage #1 as \"HS\u2011ST gear set Scuffing\"."
      },
      {
        "kind": "inference",
        "text": "Therefore the condition aligns with rule_hss_scuffing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 302,
        "line_end": 304,
        "excerpt": "Damage # Component Mode\\n1 HS\u2011ST gear set Scuffing"
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "The IMS\u2011ST gear set showed multiple damage mechanisms (fretting corrosion, scuffing, polishing wear) as recorded in Table\u202f5, supporting the rule for IMS gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #3 lists \"IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes map to the rule's listed failure_mode array."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 305,
        "line_end": 306,
        "excerpt": "3 IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear"
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "Overheating was observed on the high\u2011speed shaft downwind bearings, matching the rule for HS\u2011SH downwind bearing overheating.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #2 records \"HS\u2011SH downwind bearings Overheating\"."
      },
      {
        "kind": "inference",
        "text": "This directly satisfies rule_hs_downwind_bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 304,
        "line_end": 305,
        "excerpt": "2 HS\u2011SH downwind bearings Overheating"
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "Damage to IMS\u2011SH upwind and downwind bearings (assembly damage, dents, scuffing) is documented, supporting the rule that sensor AN6 (mounted on IMS\u2011SH) can detect bearing damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #4 and #5 describe IMS\u2011SH upwind bearing and downwind bearings with assembly damage, scuffing, dents."
      },
      {
        "kind": "condition_check",
        "text": "Sensor AN6 is located on IMS\u2011SH (radial) per Table\u202f3."
      },
      {
        "kind": "inference",
        "text": "Thus AN6 can capture the bearing damage indicated by rule_ims_bearing_an6."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 306,
        "line_end": 308,
        "excerpt": "4 IMS\u2011SH upwind bearing Assembly damage, scuffing, dents\\n5 IMS\u2011SH downwind bearings Assembly damage, dents"
      }
    ]
  },
  "rule_planetary_ring_sun": {
    "summary": "Scuffing, polishing wear, and fretting corrosion were observed on the annulus/ring gear and sun pinion, aligning with the rule for planetary ring/sun damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #6 lists \"Annulus/ring gear, or sun pinion Scuffing and polishing, fretting corrosion\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes correspond to t
```

## File: `sources_bibliography.json`

_The PDF provides the gearbox overall ratio (81.49) L78‑L79, bearing types and part numbers L155‑L184, sensor locations and models L261‑L268, and a detailed damage table (Table 5) L302‑L310. These facts were used to populate component, sensor, bearing, damage, and frequency registries and to justify hypothesis rules with line‑level citations._

### merge `sources` (+ ['nrel_benchmark_dataset_2024'])

**Before:**
```json
{
  "nrel_grc_benchmark": {
    "title": "NREL Gearbox Reliability Collaborative (GRC) Benchmark Datasets",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2011,
    "type": "dataset",
    "url": "https://www.nrel.gov/wind/nwtc/gears-datasets.html",
    "notes": "Healthy (H1\u2013H10) and damaged (D1\u2013D10) dynamometer recordings; Table 5 damage inventory."
  },
  "nrel_failure_analysis_sr5000": {
    "title": "Gearbox Reliability Collaborative Failure Analysis Report",
    "report_id": "NREL/SR-5000-53062",
    "authors": [
      "Sheng, S.",
      "Link, H.",
      "LaCava, W.",
      "van Dam, J.",
      "McNiff, B.",
      "Schmidt, M.",
      "Fingersh, L.J."
    ],
    "year": 2011,
    "type": "report",
    "url": "https://www.nrel.gov/docs/fy11osti/53062.pdf",
    "notes": "Teardown findings, failure modes, and vibration detectability for GRC gearbox."
  },
  "nrel_round_robin": {
    "title": "NREL GRC Vibration Analysis Round Robin",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2013,
    "type": "study",
    "notes": "Analyst consensus on weak IMS gear signatures; envelope bearing peaks on AN6 (Figures 4.7\u20134.8); trend analysis guidance."
  },
  "internal_hypothesis_rules": {
    "title": "Gearbox Analyst POC \u2014 Hypothesis Rule Engineering",
    "authors": [
      "MI Onyx POC"
    ],
    "year": 2024,
    "type": "internal",
    "notes": "Rule weights and disambiguation matrix derived from NREL references and signal-processing validation on D1\u2013D10."
  },
  "NREL_GRC_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "B. McNiff",
      "W. LaCava",
      "H. Link"
    ],
    "year": 2012,
    "type": "conference paper",
    "url": "http://www.osti.gov/bridge",
    "notes": "Presented at the 2012 Leuven Conference on Noise and Vibration Engineering"
  },
  "bearing_damage_analysis_2026": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2020,
    "type": "report",
    "url": "",
    "notes": "Comprehensive SKF publication covering bearing failure mechanisms, inspection, troubleshooting and ISO classification."
  },
  "ISO_20816_1_2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO_20816-2_2017": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings and rated speeds of 1\u202f500 r/min, 1\u202f800 r/min, 3\u202f000 r/min and 3\u202f600 r/min",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "notes": "First edition 2022\u201110; replaces ISO 7919\u20113 and ISO 10816\u20113"
  },
  "ISO_20816_4_2018": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibrations \u2014 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [],
    "year": 2018,
    "type": "standard",
    "url": null,
    "notes": "Provides evaluation zones (A\u2011D) for RMS vibration of non\u2011rotating parts and shaft\u2011relative vibration, defines ALARM/TRIP limits, and introduces the \u201ctrip multiplier\u201d for transient operation."
  },
  "ISO_20816-9_2020": {
    "title":
```

**After (proposed):**
```json
{
  "nrel_grc_benchmark": {
    "title": "NREL Gearbox Reliability Collaborative (GRC) Benchmark Datasets",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2011,
    "type": "dataset",
    "url": "https://www.nrel.gov/wind/nwtc/gears-datasets.html",
    "notes": "Healthy (H1\u2013H10) and damaged (D1\u2013D10) dynamometer recordings; Table 5 damage inventory."
  },
  "nrel_failure_analysis_sr5000": {
    "title": "Gearbox Reliability Collaborative Failure Analysis Report",
    "report_id": "NREL/SR-5000-53062",
    "authors": [
      "Sheng, S.",
      "Link, H.",
      "LaCava, W.",
      "van Dam, J.",
      "McNiff, B.",
      "Schmidt, M.",
      "Fingersh, L.J."
    ],
    "year": 2011,
    "type": "report",
    "url": "https://www.nrel.gov/docs/fy11osti/53062.pdf",
    "notes": "Teardown findings, failure modes, and vibration detectability for GRC gearbox."
  },
  "nrel_round_robin": {
    "title": "NREL GRC Vibration Analysis Round Robin",
    "authors": [
      "National Renewable Energy Laboratory"
    ],
    "year": 2013,
    "type": "study",
    "notes": "Analyst consensus on weak IMS gear signatures; envelope bearing peaks on AN6 (Figures 4.7\u20134.8); trend analysis guidance."
  },
  "internal_hypothesis_rules": {
    "title": "Gearbox Analyst POC \u2014 Hypothesis Rule Engineering",
    "authors": [
      "MI Onyx POC"
    ],
    "year": 2024,
    "type": "internal",
    "notes": "Rule weights and disambiguation matrix derived from NREL references and signal-processing validation on D1\u2013D10."
  },
  "NREL_GRC_2012": {
    "title": "Gearbox Reliability Collaborative Phase 1 and 2: Testing and Modeling Results",
    "authors": [
      "J. Keller",
      "Y. Guo",
      "B. McNiff",
      "W. LaCava",
      "H. Link"
    ],
    "year": 2012,
    "type": "conference paper",
    "url": "http://www.osti.gov/bridge",
    "notes": "Presented at the 2012 Leuven Conference on Noise and Vibration Engineering"
  },
  "bearing_damage_analysis_2026": {
    "title": "Bearing Damage and Failure Analysis",
    "authors": [
      "SKF"
    ],
    "year": 2020,
    "type": "report",
    "url": null,
    "notes": "Source document used for extracting failure mode information."
  },
  "ISO_20816_1_2016": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 1: General guidelines",
    "authors": [],
    "year": 2016,
    "type": "standard",
    "url": "https://standards.iteh.ai/catalog/standards/sist/e1185587-ea9f-44a4-81d5-adab1b23b7de/iso-20816-1-2016"
  },
  "ISO_20816-2_2017": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW, with fluid\u2011film bearings and rated speeds of 1\u202f500 r/min, 1\u202f800 r/min, 3\u202f000 r/min and 3\u202f600 r/min",
    "authors": [
      "ISO"
    ],
    "year": 2017,
    "type": "standard"
  },
  "ISO-20816-3-2022": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibration \u2014 Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30\u202f000 r/min",
    "authors": [],
    "year": 2022,
    "type": "standard",
    "notes": "First edition 2022\u201110; replaces ISO 7919\u20113 and ISO 10816\u20113"
  },
  "ISO_20816_4_2018": {
    "title": "Mechanical vibration \u2014 Measurement and evaluation of machine vibrations \u2014 Part 4: Gas turbines in excess of 3\u202fMW, with fluid\u2011film bearings",
    "authors": [],
    "year": 2018,
    "type": "standard",
    "url": null,
    "notes": "Provides evaluation zones (A\u2011D) for RMS vibration of non\u2011rotating parts and shaft\u2011relative vibration, defines ALARM/TRIP limits, and introduces the \u201ctrip multiplier\u201d for transient operation."
  },
  "ISO_20816-9_2020": {
    "title": "Mechanical vibration \u2014 Measurement and evaluatio
```

## File: `reasoning.json`

_The PDF provides the gearbox overall ratio (81.49) L78‑L79, bearing types and part numbers L155‑L184, sensor locations and models L261‑L268, and a detailed damage table (Table 5) L302‑L310. These facts were used to populate component, sensor, bearing, damage, and frequency registries and to justify hypothesis rules with line‑level citations._

### merge `chains` (+ ['rule_hss_scuffing', 'rule_ims_gear_damage', 'rule_hs_downwind_bearing', 'rule_ims_bearing_an6', 'rule_planetary_ring_sun', 'rule_planet_carrier_bearing', 'rule_misalignment', 'rule_imbalance', 'rule_non_torque_loads', 'rule_bearing_false_brinnelling', 'rule_bearing_electrical_erosion', 'rule_iso_zone_exceedance', 'rule_modulation_sidebands_gear'])

**Before:**
```json
{
  "rule_hss_scuffing": {
    "summary": "If gmf_660_hz_harmonics_elevated; SER on AN7, conclude scuffing on hs st gear set (rule `rule_hss_scuffing`). SER > 3.0 and multiple GMF harmonics favor scuffing over polishing",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN7 using analyses: gear_mesh_frequency, sideband_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_660_hz_harmonics_elevated; SER."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank scuffing on hs st gear set at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "If gmf_172_5_hz_energy_elevated on AN6, conclude fretting corrosion, scuffing, polishing wear on ims st gear set (rule `rule_ims_gear_damage`). NREL round robin: ISGM damage signatures weak in vibration; trend and baseline critical",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: fft, band_energy, trend_analysis."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: gmf_172_5_hz_energy_elevated."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank fretting corrosion, scuffing, polishing wear on ims st gear set at confidence `medium`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_round_robin",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "internal_hypothesis_rules",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "If BPFI_or_BPFO_peak on AN9, conclude overheating, bearing damage, dents on hs sh downwind bearings (rule `rule_hs_downwind_bearing`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN9 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_or_BPFO_peak."
      },
      {
        "kind": "inference",
        "text": "When required conditions match, rank overheating, bearing damage, dents on hs sh downwind bearings at confidence `high`."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_grc_benchmark",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      },
      {
        "source_id": "nrel_failure_analysis_sr5000",
        "document": null,
        "line_start": null,
        "line_end": null,
        "excerpt": null
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "If BPFI_peak on AN6, conclude assembly damage, dents, bearing damage on ims sh bearings (rule `rule_ims_bearing_an6`).",
    "steps": [
      {
        "kind": "observation",
        "text": "Collect vibration evidence from AN6 using analyses: envelope_analysis, bearing_frequencies."
      },
      {
        "kind": "condition_check",
        "text": "Verify rule conditions: BPFI_peak."
      }
```

**After (proposed):**
```json
{
  "rule_hss_scuffing": {
    "summary": "The damaged gearbox exhibited scuffing on the high\u2011speed stage gear set, matching the hypothesis rule for HS\u2011ST gear scuffing.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 lists damage #1 as \"HS\u2011ST gear set Scuffing\"."
      },
      {
        "kind": "inference",
        "text": "Therefore the condition aligns with rule_hss_scuffing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 302,
        "line_end": 304,
        "excerpt": "Damage # Component Mode\\n1 HS\u2011ST gear set Scuffing"
      }
    ]
  },
  "rule_ims_gear_damage": {
    "summary": "The IMS\u2011ST gear set showed multiple damage mechanisms (fretting corrosion, scuffing, polishing wear) as recorded in Table\u202f5, supporting the rule for IMS gear damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #3 lists \"IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes map to the rule's listed failure_mode array."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 305,
        "line_end": 306,
        "excerpt": "3 IMS\u2011ST gear set Fretting corrosion, scuffing, polishing wear"
      }
    ]
  },
  "rule_hs_downwind_bearing": {
    "summary": "Overheating was observed on the high\u2011speed shaft downwind bearings, matching the rule for HS\u2011SH downwind bearing overheating.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #2 records \"HS\u2011SH downwind bearings Overheating\"."
      },
      {
        "kind": "inference",
        "text": "This directly satisfies rule_hs_downwind_bearing."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 304,
        "line_end": 305,
        "excerpt": "2 HS\u2011SH downwind bearings Overheating"
      }
    ]
  },
  "rule_ims_bearing_an6": {
    "summary": "Damage to IMS\u2011SH upwind and downwind bearings (assembly damage, dents, scuffing) is documented, supporting the rule that sensor AN6 (mounted on IMS\u2011SH) can detect bearing damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #4 and #5 describe IMS\u2011SH upwind bearing and downwind bearings with assembly damage, scuffing, dents."
      },
      {
        "kind": "condition_check",
        "text": "Sensor AN6 is located on IMS\u2011SH (radial) per Table\u202f3."
      },
      {
        "kind": "inference",
        "text": "Thus AN6 can capture the bearing damage indicated by rule_ims_bearing_an6."
      }
    ],
    "source_citations": [
      {
        "source_id": "nrel_benchmark_dataset_2024",
        "document": "Vibration Condition Monitoring Benchmarking Datasets (1).pdf",
        "line_start": 306,
        "line_end": 308,
        "excerpt": "4 IMS\u2011SH upwind bearing Assembly damage, scuffing, dents\\n5 IMS\u2011SH downwind bearings Assembly damage, dents"
      }
    ]
  },
  "rule_planetary_ring_sun": {
    "summary": "Scuffing, polishing wear, and fretting corrosion were observed on the annulus/ring gear and sun pinion, aligning with the rule for planetary ring/sun damage.",
    "steps": [
      {
        "kind": "observation",
        "text": "Table\u202f5 damage #6 lists \"Annulus/ring gear, or sun pinion Scuffing and polishing, fretting corrosion\"."
      },
      {
        "kind": "inference",
        "text": "These failure modes correspond to t
```

## File: `component_registry.json`

_The PDF provides the gearbox overall ratio (81.49) L78‑L79, bearing types and part numbers L155‑L184, sensor locations and models L261‑L268, and a detailed damage table (Table 5) L302‑L310. These facts were used to populate component, sensor, bearing, damage, and frequency registries and to justify hypothesis rules with line‑level citations._

### merge `stages` (+ ['planetary_stage', 'low_speed_shaft', 'intermediate_stage', 'high_speed_stage'])

**Before:**
```json
{
  "planetary_stage": {
    "name": "Low-Speed Planetary Stage",
    "abbreviation": "LS-ST",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ],
    "sensors_influenced": [
      "AN5"
    ]
  },
  "low_speed_shaft": {
    "name": "Low-Speed Shaft",
    "abbreviation": "LS-SH",
    "sensors_primary": [
      "AN5"
    ],
    "note": "AN5 per NREL Table 3 is LS-SH radial; monitors shaft dynamics and planetary influence"
  },
  "intermediate_stage": {
    "name": "Intermediate-Speed Stage",
    "abbreviation": "IMS-ST",
    "sensors_primary": [
      "AN6"
    ]
  },
  "high_speed_stage": {
    "name": "High-Speed Stage",
    "abbreviation": "HS-ST",
    "sensors_primary": [
      "AN7",
      "AN8",
      "AN9"
    ]
  }
}
```

**After (proposed):**
```json
{
  "planetary_stage": {
    "name": "Planetary Stage",
    "abbreviation": "LS-ST",
    "sensors_primary": [
      "AN3",
      "AN4",
      "AN10"
    ],
    "sensors_influenced": [
      "AN5"
    ]
  },
  "low_speed_shaft": {
    "name": "Low Speed Shaft",
    "abbreviation": "LS-SH",
    "sensors_primary": [
      "AN5"
    ],
    "note": "AN5 per NREL Table 3 is LS-SH radial; monitors shaft dynamics and planetary influence"
  },
  "intermediate_stage": {
    "name": "Intermediate Stage",
    "abbreviation": "IMS-ST",
    "sensors_primary": [
      "AN6"
    ]
  },
  "high_speed_stage": {
    "name": "High Speed Stage",
    "abbreviation": "HS-ST",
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
{
  "AN3": {
    "stage_primary": "planetary_stage",
    "component": "ring_gear",
    "monitoring_groups": [
      "planetary_stage",
      "ring_gear_monitoring"
    ]
  },
  "AN4": {
    "stage_primary": "planetary_stage",
    "component": "ring_gear",
    "monitoring_groups": [
      "planetary_stage",
      "ring_gear_monitoring"
    ]
  },
  "AN5": {
    "stage_primary": "low_speed_shaft",
    "stage_influenced_by": [
      "planetary_stage"
    ],
    "component": "low_speed_shaft",
    "monitoring_groups": [
      "low_speed_shaft",
      "shaft_monitoring"
    ]
  },
  "AN6": {
    "stage_primary": "intermediate_stage",
    "component": "intermediate_speed_shaft",
    "monitoring_groups": [
      "intermediate_stage",
      "shaft_monitoring",
      "ims_bearing_monitoring",
      "bearing_monitoring"
    ],
    "note": "NREL round robin: IMS bearing BPFI detectable on AN6"
  },
  "AN7": {
    "stage_primary": "high_speed_stage",
    "component": "high_speed_shaft",
    "monitoring_groups": [
      "high_speed_stage",
      "shaft_monitoring"
    ]
  },
  "AN8": {
    "stage_primary": "high_speed_stage",
    "component": "hs_upwind_bearing",
    "bearing_id": "HS-SH-A",
    "monitoring_groups": [
      "high_speed_stage",
      "bearing_monitoring"
    ]
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "hs_downwind_bearing",
    "bearing_ids": [
      "HS-SH-B",
      "HS-SH-C"
    ],
    "monitoring_groups": [
      "high_speed_stage",
      "bearing_monitoring"
    ]
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "planet_carrier",
    "monitoring_groups": [
      "planetary_stage"
    ]
  }
}
```

**After (proposed):**
```json
{
  "AN3": {
    "stage_primary": "planetary_stage",
    "component": "ring_gear",
    "monitoring_groups": [
      "planetary_stage",
      "ring_gear_monitoring"
    ]
  },
  "AN4": {
    "stage_primary": "planetary_stage",
    "component": "ring_gear",
    "monitoring_groups": [
      "planetary_stage",
      "ring_gear_monitoring"
    ]
  },
  "AN5": {
    "stage_primary": "low_speed_shaft",
    "stage_influenced_by": [
      "planetary_stage"
    ],
    "component": "low_speed_shaft",
    "monitoring_groups": [
      "low_speed_shaft",
      "shaft_monitoring"
    ]
  },
  "AN6": {
    "stage_primary": "intermediate_stage",
    "component": "intermediate_shaft",
    "monitoring_groups": [
      "intermediate_stage",
      "shaft_monitoring",
      "ims_bearing_monitoring",
      "bearing_monitoring"
    ],
    "note": "NREL round robin: IMS bearing BPFI detectable on AN6"
  },
  "AN7": {
    "stage_primary": "high_speed_stage",
    "component": "high_speed_shaft",
    "monitoring_groups": [
      "high_speed_stage",
      "shaft_monitoring"
    ]
  },
  "AN8": {
    "stage_primary": "high_speed_stage",
    "component": "hs_sh_upwind_bearing",
    "bearing_id": "HS-SH-A",
    "monitoring_groups": [
      "high_speed_stage",
      "bearing_monitoring"
    ]
  },
  "AN9": {
    "stage_primary": "high_speed_stage",
    "component": "hs_sh_downwind_bearing",
    "bearing_ids": [
      "HS-SH-B",
      "HS-SH-C"
    ],
    "monitoring_groups": [
      "high_speed_stage",
      "bearing_monitoring"
    ]
  },
  "AN10": {
    "stage_primary": "planetary_stage",
    "component": "planet_carrier_downwind",
    "monitoring_groups": [
      "planetary_stage"
    ]
  }
}
```

### merge `damage_locations` (+ ['damage_1', 'damage_2', 'damage_3', 'damage_4', 'damage_5', 'damage_6', 'damage_7'])

**Before:**
```json
{
  "damage_1": {
    "nrel_table_5_id": 1,
    "component_id": "hs_st_gear_set",
    "name": "HS-ST Gear Set",
    "verified_failures": [
      "scuffing"
    ],
    "sensors": [
      "AN7",
      "AN8",
      "AN9"
    ]
  },
  "damage_2": {
    "nrel_table_5_id": 2,
    "component_id": "hs_sh_downwind_bearings",
    "name": "HS-SH Downwind Bearings",
    "verified_failures": [
      "overheating"
    ],
    "sensors": [
      "AN9"
    ],
    "bearing_ids": [
      "HS-SH-B",
      "HS-SH-C"
    ]
  },
  "damage_3": {
    "nrel_table_5_id": 3,
    "component_id": "ims_st_gear_set",
    "name": "IMS-ST Gear Set",
    "verified_failures": [
      "fretting_corrosion",
      "scuffing",
      "polishing_wear"
    ],
    "sensors": [
      "AN6"
    ]
  },
  "damage_4": {
    "nrel_table_5_id": 4,
    "component_id": "ims_sh_upwind_bearing",
    "name": "IMS-SH Upwind Bearing",
    "verified_failures": [
      "assembly_damage",
      "scuffing",
      "dents"
    ],
    "sensors": [
      "AN6"
    ],
    "bearing_id": "IMS-SH-A"
  },
  "damage_5": {
    "nrel_table_5_id": 5,
    "component_id": "ims_sh_downwind_bearings",
    "name": "IMS-SH Downwind Bearings",
    "verified_failures": [
      "assembly_damage",
      "dents"
    ],
    "sensors": [
      "AN6"
    ],
    "bearing_ids": [
      "IMS-SH-B",
      "IMS-SH-C"
    ]
  },
  "damage_6": {
    "nrel_table_5_id": 6,
    "component_id": "ring_gear_or_sun_pinion",
    "name": "Annulus/Ring Gear or Sun Pinion",
    "verified_failures": [
      "scuffing",
      "polishing_wear",
      "fretting_corrosion"
    ],
    "sensors": [
      "AN3",
      "AN4",
      "AN5"
    ]
  },
  "damage_7": {
    "nrel_table_5_id": 7,
    "component_id": "planet_carrier_upwind_bearing",
    "name": "Planet Carrier Upwind Bearing",
    "verified_failures": [
      "fretting_corrosion"
    ],
    "sensors": [
      "AN10"
    ],
    "bearing_id": "PLC-A"
  }
}
```

**After (proposed):**
```json
{
  "damage_1": {
    "nrel_table_5_id": 1,
    "component_id": "HS-ST gear set",
    "name": "HS-ST Gear Set",
    "verified_failures": [],
    "sensors": [
      "AN7",
      "AN8",
      "AN9"
    ]
  },
  "damage_2": {
    "nrel_table_5_id": 2,
    "component_id": "HS-SH downwind bearings",
    "name": "HS-SH Downwind Bearings",
    "verified_failures": [],
    "sensors": [
      "AN9"
    ],
    "bearing_ids": [
      "HS-SH-B",
      "HS-SH-C"
    ]
  },
  "damage_3": {
    "nrel_table_5_id": 3,
    "component_id": "IMS-ST gear set",
    "name": "IMS-ST Gear Set",
    "verified_failures": [],
    "sensors": [
      "AN6"
    ]
  },
  "damage_4": {
    "nrel_table_5_id": 4,
    "component_id": "IMS-SH upwind bearing",
    "name": "IMS-SH Upwind Bearing",
    "verified_failures": [],
    "sensors": [
      "AN6"
    ],
    "bearing_id": "IMS-SH-A"
  },
  "damage_5": {
    "nrel_table_5_id": 5,
    "component_id": "IMS-SH downwind bearings",
    "name": "IMS-SH Downwind Bearings",
    "verified_failures": [],
    "sensors": [
      "AN6"
    ],
    "bearing_ids": [
      "IMS-SH-B",
      "IMS-SH-C"
    ]
  },
  "damage_6": {
    "nrel_table_5_id": 6,
    "component_id": "Annulus/ring gear or sun pinion",
    "name": "Annulus/Ring Gear or Sun Pinion",
    "verified_failures": [],
    "sensors": [
      "AN3",
      "AN4",
      "AN5"
    ]
  },
  "damage_7": {
    "nrel_table_5_id": 7,
    "component_id": "Planet carrier upwind bearing",
    "name": "Planet Carrier Upwind Bearing",
    "verified_failures": [],
    "sensors": [
      "AN10"
    ],
    "bearing_id": "PLC-A"
  }
}
```

## File: `sensor_locations.json`

_The PDF provides the gearbox overall ratio (81.49) L78‑L79, bearing types and part numbers L155‑L184, sensor locations and models L261‑L268, and a detailed damage table (Table 5) L302‑L310. These facts were used to populate component, sensor, bearing, damage, and frequency registries and to justify hypothesis rules with line‑level citations._

### merge `sensors` (+ ['AN3', 'AN4', 'AN5', 'AN6', 'AN7', 'AN8', 'AN9', 'AN10'])

**Before:**
```json
{
  "AN3": {
    "sensor_id": "AN3",
    "monitoring_region": "PLANETARY_STAGE",
    "groups": [
      "planetary_stage",
      "ring_gear_monitoring"
    ],
    "hierarchy": {
      "asset": "Gearbox",
      "stage": "Low-Speed Planetary Stage",
      "component": "Ring Gear",
      "sensor": "AN3"
    },
    "name": "Ring Gear Radial 6 O'Clock",
    "component": "Ring Gear",
    "stage": "Low-Speed Planetary Stage",
    "mounting_orientation": "Radial",
    "physical_position": "6 o'clock",
    "sensor_model": "IMI 626B02",
    "units": "m/s^2",
    "criticality": "High",
    "purpose": [
      "Monitor ring gear vibration",
      "Detect planetary stage abnormalities",
      "Detect gear mesh related anomalies",
      "Detect load transfer abnormalities"
    ],
    "related_failures": [
      "Scuffing",
      "Fretting Corrosion",
      "Polishing Wear",
      "Gear Wear"
    ],
    "confidence": {
      "location": "verified_from_nrel_dataset",
      "sensor_model": "verified_from_nrel_dataset",
      "units": "verified_from_nrel_dataset",
      "stage": "inferred_from_sensor_location",
      "component": "inferred_from_sensor_location",
      "criticality": "engineering_inference",
      "purpose": "engineering_inference",
      "related_failures": "engineering_inference"
    }
  },
  "AN4": {
    "sensor_id": "AN4",
    "monitoring_region": "PLANETARY_STAGE",
    "groups": [
      "planetary_stage",
      "ring_gear_monitoring"
    ],
    "hierarchy": {
      "asset": "Gearbox",
      "stage": "Low-Speed Planetary Stage",
      "component": "Ring Gear",
      "sensor": "AN4"
    },
    "name": "Ring Gear Radial 12 O'Clock",
    "component": "Ring Gear",
    "stage": "Low-Speed Planetary Stage",
    "mounting_orientation": "Radial",
    "physical_position": "12 o'clock",
    "sensor_model": "IMI 626B02",
    "units": "m/s^2",
    "criticality": "High",
    "purpose": [
      "Monitor ring gear vibration",
      "Cross-check AN3 observations",
      "Detect planetary stage abnormalities"
    ],
    "related_failures": [
      "Scuffing",
      "Fretting Corrosion",
      "Polishing Wear",
      "Gear Wear"
    ],
    "confidence": {
      "location": "verified_from_nrel_dataset",
      "sensor_model": "verified_from_nrel_dataset",
      "units": "verified_from_nrel_dataset",
      "stage": "inferred_from_sensor_location",
      "component": "inferred_from_sensor_location",
      "criticality": "engineering_inference",
      "purpose": "engineering_inference",
      "related_failures": "engineering_inference"
    }
  },
  "AN5": {
    "sensor_id": "AN5",
    "monitoring_region": "LS_SH",
    "groups": [
      "low_speed_shaft",
      "shaft_monitoring"
    ],
    "hierarchy": {
      "asset": "Gearbox",
      "stage": "Low-Speed Shaft",
      "component": "Low-Speed Shaft",
      "sensor": "AN5"
    },
    "name": "LS-SH Radial",
    "component": "Low-Speed Shaft",
    "stage": "Low-Speed Shaft",
    "mounting_orientation": "Radial",
    "sensor_model": "IMI 622B01",
    "units": "m/s^2",
    "criticality": "Medium",
    "purpose": [
      "Monitor low-speed shaft dynamics",
      "Detect imbalance",
      "Detect misalignment",
      "Monitor planetary stage influence"
    ],
    "related_failures": [
      "Misalignment",
      "Imbalance",
      "Scuffing",
      "Fretting Corrosion",
      "Polishing Wear"
    ],
    "confidence": {
      "location": "verified_from_nrel_dataset",
      "sensor_model": "verified_from_nrel_dataset",
      "units": "verified_from_nrel_dataset",
      "stage": "inferred_from_sensor_location",
      "component": "inferred_from_sensor_location",
      "criticality": "engineering_inference",
      "purpose": "engineering_inference",
      "related_failures": "engineering_inference"
    }
  },
  "AN6": {
    "sensor_id": "AN6",
    "monitoring_region": "IMS_ST",
    "groups": [
      "intermediate_stage",
      "shaft_monitoring",
      "ims_bearing_monitoring",
      "bearing_monitoring"
    
```

**After (proposed):**
```json
{
  "AN3": {
    "sensor_id": "AN3",
    "monitoring_region": "ring gear",
    "groups": [
      "planetary_stage",
      "ring_gear_monitoring"
    ],
    "hierarchy": {
      "asset": "Gearbox",
      "stage": "Low-Speed Planetary Stage",
      "component": "Ring Gear",
      "sensor": "AN3"
    },
    "name": "Ring Gear Radial 6 O'Clock",
    "component": "Ring Gear",
    "stage": "Low-Speed Planetary Stage",
    "mounting_orientation": "Radial",
    "physical_position": "6 o'clock",
    "sensor_model": "IMI 626B02",
    "units": "m/s^2",
    "criticality": "High",
    "purpose": [
      "Monitor ring gear vibration",
      "Detect planetary stage abnormalities",
      "Detect gear mesh related anomalies",
      "Detect load transfer abnormalities"
    ],
    "related_failures": [
      "Scuffing",
      "Fretting Corrosion",
      "Polishing Wear",
      "Gear Wear"
    ],
    "confidence": {
      "location": "verified_from_nrel_dataset",
      "sensor_model": "verified_from_nrel_dataset",
      "units": "verified_from_nrel_dataset",
      "stage": "inferred_from_sensor_location",
      "component": "inferred_from_sensor_location",
      "criticality": "engineering_inference",
      "purpose": "engineering_inference",
      "related_failures": "engineering_inference"
    },
    "location": "Ring gear",
    "direction": "radial"
  },
  "AN4": {
    "sensor_id": "AN4",
    "monitoring_region": "ring gear",
    "groups": [
      "planetary_stage",
      "ring_gear_monitoring"
    ],
    "hierarchy": {
      "asset": "Gearbox",
      "stage": "Low-Speed Planetary Stage",
      "component": "Ring Gear",
      "sensor": "AN4"
    },
    "name": "Ring Gear Radial 12 O'Clock",
    "component": "Ring Gear",
    "stage": "Low-Speed Planetary Stage",
    "mounting_orientation": "Radial",
    "physical_position": "12 o'clock",
    "sensor_model": "IMI 626B02",
    "units": "m/s^2",
    "criticality": "High",
    "purpose": [
      "Monitor ring gear vibration",
      "Cross-check AN3 observations",
      "Detect planetary stage abnormalities"
    ],
    "related_failures": [
      "Scuffing",
      "Fretting Corrosion",
      "Polishing Wear",
      "Gear Wear"
    ],
    "confidence": {
      "location": "verified_from_nrel_dataset",
      "sensor_model": "verified_from_nrel_dataset",
      "units": "verified_from_nrel_dataset",
      "stage": "inferred_from_sensor_location",
      "component": "inferred_from_sensor_location",
      "criticality": "engineering_inference",
      "purpose": "engineering_inference",
      "related_failures": "engineering_inference"
    },
    "location": "Ring gear",
    "direction": "radial"
  },
  "AN5": {
    "sensor_id": "AN5",
    "monitoring_region": "low speed shaft",
    "groups": [
      "low_speed_shaft",
      "shaft_monitoring"
    ],
    "hierarchy": {
      "asset": "Gearbox",
      "stage": "Low-Speed Shaft",
      "component": "Low-Speed Shaft",
      "sensor": "AN5"
    },
    "name": "LS-SH Radial",
    "component": "Low-Speed Shaft",
    "stage": "Low-Speed Shaft",
    "mounting_orientation": "Radial",
    "sensor_model": "IMI 622B01",
    "units": "m/s^2",
    "criticality": "Medium",
    "purpose": [
      "Monitor low-speed shaft dynamics",
      "Detect imbalance",
      "Detect misalignment",
      "Monitor planetary stage influence"
    ],
    "related_failures": [
      "Misalignment",
      "Imbalance",
      "Scuffing",
      "Fretting Corrosion",
      "Polishing Wear"
    ],
    "confidence": {
      "location": "verified_from_nrel_dataset",
      "sensor_model": "verified_from_nrel_dataset",
      "units": "verified_from_nrel_dataset",
      "stage": "inferred_from_sensor_location",
      "component": "inferred_from_sensor_location",
      "criticality": "engineering_inference",
      "purpose": "engineering_inference",
      "related_failures": "engineering_inference"
    },
    "location": "Low Speed Shaft",
    "direction": "radial"
  },
  "AN6": {
    "sensor_id": "AN
```

## File: `bearing_catalog.json`

_The PDF provides the gearbox overall ratio (81.49) L78‑L79, bearing types and part numbers L155‑L184, sensor locations and models L261‑L268, and a detailed damage table (Table 5) L302‑L310. These facts were used to populate component, sensor, bearing, damage, and frequency registries and to justify hypothesis rules with line‑level citations._

### merge `planet_carrier` (+ ['PLC-A', 'PLC-B'])

**Before:**
```json
{
  "PLC-A": {
    "type": "fcCRB",
    "manufacturer": "INA",
    "part_number": "SL 18 1892E",
    "position": "upwind",
    "monitored_by_sensors": [
      "AN10"
    ],
    "damage_location_id": "damage_7",
    "verified_failures": [
      "fretting_corrosion"
    ]
  },
  "PLC-B": {
    "type": "fcCRB",
    "manufacturer": "INA",
    "part_number": "SL 18 1880 72/K10",
    "position": "downwind",
    "monitored_by_sensors": [
      "AN10"
    ]
  }
}
```

**After (proposed):**
```json
{
  "PLC-A": {
    "type": "full\u2011complement cylindrical roller bearing (fcCRB)",
    "manufacturer": "INA",
    "part_number": "SL 18 1892E",
    "position": "upwind",
    "monitored_by_sensors": [],
    "damage_location_id": "damage_7",
    "verified_failures": [
      "fretting_corrosion"
    ]
  },
  "PLC-B": {
    "type": "full\u2011complement cylindrical roller bearing (fcCRB)",
    "manufacturer": "INA",
    "part_number": "SL 18 1880 72/K10",
    "position": "downwind",
    "monitored_by_sensors": []
  }
}
```

### merge `planet` (+ ['PL-A', 'PL-B'])

**Before:**
```json
{
  "PL-A": {
    "type": "CRB",
    "manufacturer": "FAG",
    "part_number": "NJ2232E.M1.C3",
    "monitored_by_sensors": []
  },
  "PL-B": {
    "type": "CRB",
    "manufacturer": "FAG",
    "part_number": "NJ2232E.M1.C3",
    "monitored_by_sensors": []
  }
}
```

**After (proposed):**
```json
{
  "PL-A": {
    "type": "cylindrical roller bearing (CRB)",
    "manufacturer": "FAG",
    "part_number": "NJ2232E.M1.C3",
    "monitored_by_sensors": []
  },
  "PL-B": {
    "type": "cylindrical roller bearing (CRB)",
    "manufacturer": "FAG",
    "part_number": "NJ2232E.M1.C3",
    "monitored_by_sensors": []
  }
}
```

### merge `low_speed_shaft` (+ ['LS-SH-A', 'LS-SH-B', 'LS-SH-C'])

**Before:**
```json
{
  "LS-SH-A": {
    "type": "fcCRB",
    "manufacturer": "INA",
    "part_number": "SL 18 1856E",
    "position": "upwind",
    "monitored_by_sensors": [
      "AN5"
    ]
  },
  "LS-SH-B": {
    "type": "TRB",
    "manufacturer": "SKF",
    "part_number": "32948",
    "position": "downwind",
    "monitored_by_sensors": [
      "AN5"
    ]
  },
  "LS-SH-C": {
    "type": "TRB",
    "manufacturer": "SKF",
    "part_number": "32948",
    "position": "downwind",
    "monitored_by_sensors": [
      "AN5"
    ]
  }
}
```

**After (proposed):**
```json
{
  "LS-SH-A": {
    "type": "full\u2011complement cylindrical roller bearing (fcCRB)",
    "manufacturer": "INA",
    "part_number": "SL 18 1856E",
    "position": "upwind",
    "monitored_by_sensors": []
  },
  "LS-SH-B": {
    "type": "tapered roller bearing (TRB)",
    "manufacturer": "SKF",
    "part_number": "32948",
    "position": "downwind",
    "monitored_by_sensors": []
  },
  "LS-SH-C": {
    "type": "tapered roller bearing (TRB)",
    "manufacturer": "SKF",
    "part_number": "32948",
    "position": "downwind",
    "monitored_by_sensors": []
  }
}
```

### merge `intermediate_speed_shaft` (+ ['IMS-SH-A', 'IMS-SH-B', 'IMS-SH-C'])

**Before:**
```json
{
  "IMS-SH-A": {
    "type": "CRB",
    "manufacturer": "FAG",
    "part_number": "NU2220E.M1.C3",
    "position": "upwind",
    "monitored_by_sensors": [
      "AN6"
    ],
    "damage_location_id": "damage_4",
    "verified_failures": [
      "assembly_damage",
      "scuffing",
      "dents"
    ]
  },
  "IMS-SH-B": {
    "type": "TRB",
    "manufacturer": "SKF",
    "part_number": "32032 X",
    "position": "downwind",
    "monitored_by_sensors": [
      "AN6"
    ],
    "damage_location_id": "damage_5",
    "verified_failures": [
      "assembly_damage",
      "dents"
    ]
  },
  "IMS-SH-C": {
    "type": "TRB",
    "manufacturer": "SKF",
    "part_number": "32032 X",
    "position": "downwind",
    "monitored_by_sensors": [
      "AN6"
    ],
    "damage_location_id": "damage_5",
    "verified_failures": [
      "assembly_damage",
      "dents"
    ]
  }
}
```

**After (proposed):**
```json
{
  "IMS-SH-A": {
    "type": "cylindrical roller bearing (CRB)",
    "manufacturer": "FAG",
    "part_number": "NU2220E.M1.C3",
    "position": "upwind",
    "monitored_by_sensors": [],
    "damage_location_id": "damage_4",
    "verified_failures": [
      "assembly_damage",
      "scuffing",
      "dents"
    ]
  },
  "IMS-SH-B": {
    "type": "tapered roller bearing (TRB)",
    "manufacturer": "SKF",
    "part_number": "32032 X",
    "position": "downwind",
    "monitored_by_sensors": [],
    "damage_location_id": "damage_5",
    "verified_failures": [
      "assembly_damage",
      "dents"
    ]
  },
  "IMS-SH-C": {
    "type": "tapered roller bearing (TRB)",
    "manufacturer": "SKF",
    "part_number": "32032 X",
    "position": "downwind",
    "monitored_by_sensors": [],
    "damage_location_id": "damage_5",
    "verified_failures": [
      "assembly_damage",
      "dents"
    ]
  }
}
```

### merge `high_speed_shaft` (+ ['HS-SH-A', 'HS-SH-B', 'HS-SH-C'])

**Before:**
```json
{
  "HS-SH-A": {
    "type": "CRB",
    "manufacturer": "FAG",
    "part_number": "NU2220E.M1.C3",
    "position": "upwind",
    "monitored_by_sensors": [
      "AN8"
    ]
  },
  "HS-SH-B": {
    "type": "TRB",
    "manufacturer": "SKF",
    "part_number": "32222 J2",
    "position": "downwind",
    "monitored_by_sensors": [
      "AN9"
    ],
    "damage_location_id": "damage_2",
    "verified_failures": [
      "overheating"
    ]
  },
  "HS-SH-C": {
    "type": "TRB",
    "manufacturer": "SKF",
    "part_number": "32222 J2",
    "position": "downwind",
    "monitored_by_sensors": [
      "AN9"
    ],
    "damage_location_id": "damage_2",
    "verified_failures": [
      "overheating"
    ]
  }
}
```

**After (proposed):**
```json
{
  "HS-SH-A": {
    "type": "cylindrical roller bearing (CRB)",
    "manufacturer": "FAG",
    "part_number": "NU2220E.M1.C3",
    "position": "upwind",
    "monitored_by_sensors": []
  },
  "HS-SH-B": {
    "type": "tapered roller bearing (TRB)",
    "manufacturer": "SKF",
    "part_number": "32222 J2",
    "position": "downwind",
    "monitored_by_sensors": [],
    "damage_location_id": "damage_2",
    "verified_failures": [
      "overheating"
    ]
  },
  "HS-SH-C": {
    "type": "tapered roller bearing (TRB)",
    "manufacturer": "SKF",
    "part_number": "32222 J2",
    "position": "downwind",
    "monitored_by_sensors": [],
    "damage_location_id": "damage_2",
    "verified_failures": [
      "overheating"
    ]
  }
}
```

## File: `gearbox_damage_history.json`

_The PDF provides the gearbox overall ratio (81.49) L78‑L79, bearing types and part numbers L155‑L184, sensor locations and models L261‑L268, and a detailed damage table (Table 5) L302‑L310. These facts were used to populate component, sensor, bearing, damage, and frequency registries and to justify hypothesis rules with line‑level citations._

### merge `damage_assessment` (+ ['damage_1', 'damage_2', 'damage_3', 'damage_4', 'damage_5', 'damage_6', 'damage_7'])

**Before:**
```json
{
  "source": "NREL Benchmarking Datasets Table 5; NREL Failure Analysis Report SR-5000-53062",
  "confidence": "verified_from_dataset",
  "root_cause": "Assembly damage and oil starvation from two loss-of-oil field events"
}
```

**After (proposed):**
```json
{
  "source": "NREL Benchmarking Datasets Table 5; NREL Failure Analysis Report SR-5000-53062",
  "confidence": "verified_from_dataset",
  "root_cause": "Assembly damage and oil starvation from two loss-of-oil field events",
  "damage_1": {
    "component": "HS-ST gear set",
    "failure_modes": [
      "scuffing"
    ]
  },
  "damage_2": {
    "component": "HS-SH downwind bearings",
    "failure_modes": [
      "overheating"
    ]
  },
  "damage_3": {
    "component": "IMS-ST gear set",
    "failure_modes": [
      "fretting_corrosion",
      "scuffing",
      "polishing_wear"
    ]
  },
  "damage_4": {
    "component": "IMS-SH upwind bearing",
    "failure_modes": [
      "assembly_damage",
      "scuffing",
      "dents"
    ]
  },
  "damage_5": {
    "component": "IMS-SH downwind bearings",
    "failure_modes": [
      "assembly_damage",
      "dents"
    ]
  },
  "damage_6": {
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "scuffing",
      "polishing_wear",
      "fretting_corrosion"
    ]
  },
  "damage_7": {
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "fretting_corrosion"
    ]
  }
}
```

### append to `nrel_table_5_damage`

```json
[
  {
    "damage_number": 1,
    "component": "HS-ST gear set",
    "failure_modes": [
      "scuffing"
    ],
    "damage_location_id": "damage_1"
  },
  {
    "damage_number": 2,
    "component": "HS-SH downwind bearings",
    "failure_modes": [
      "overheating"
    ],
    "damage_location_id": "damage_2"
  },
  {
    "damage_number": 3,
    "component": "IMS-ST gear set",
    "failure_modes": [
      "fretting_corrosion",
      "scuffing",
      "polishing_wear"
    ],
    "damage_location_id": "damage_3"
  },
  {
    "damage_number": 4,
    "component": "IMS-SH upwind bearing",
    "failure_modes": [
      "assembly_damage",
      "scuffing",
      "dents"
    ],
    "damage_location_id": "damage_4"
  },
  {
    "damage_number": 5,
    "component": "IMS-SH downwind bearings",
    "failure_modes": [
      "assembly_damage",
      "dents"
    ],
    "damage_location_id": "damage_5"
  },
  {
    "damage_number": 6,
    "component": "Annulus/ring gear or sun pinion",
    "failure_modes": [
      "scuffing",
      "polishing_wear",
      "fretting_corrosion"
    ],
    "damage_location_id": "damage_6"
  },
  {
    "damage_number": 7,
    "component": "Planet carrier upwind bearing",
    "failure_modes": [
      "fretting_corrosion"
    ],
    "damage_location_id": "damage_7"
  }
]
```

## File: `frequency_reference.json`

_The PDF provides the gearbox overall ratio (81.49) L78‑L79, bearing types and part numbers L155‑L184, sensor locations and models L261‑L268, and a detailed damage table (Table 5) L302‑L310. These facts were used to populate component, sensor, bearing, damage, and frequency registries and to justify hypothesis rules with line‑level citations._

## Publish

```bash
py -m src.gearbox_analyst knowledge publish --proposal 2026-06-19T10-35-44
```
