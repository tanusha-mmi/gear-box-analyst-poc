# Knowledge compile proposal — review

**Proposal ID:** `2026-06-12T06-24-29`
**Created:** 2026-06-12T06:24:29.755903+00:00

## Source documents

- `bearing damage and failure analysis.pdf` (hash `f9474ccf…`)

## Proposed changes

## File: `sources_bibliography.json`

_The source document details bearing failure mechanisms such as false brinelling (static vibration induced dents), electrical erosion (current leakage causing craters and fluting), and spalling (material fatigue). These mechanisms are not present in the existing knowledge base, prompting the addition of three new failure modes and two hypothesis rules that map the described symptoms to the AN3‑AN10 sensor suite and envelope analysis of high‑speed bearing sensors. The document is a SKF technical report, thus a bibliography entry for it is added._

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
  }
}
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
    "url": "",
    "notes": "Comprehensive SKF publication covering bearing failure mechanisms, inspection, troubleshooting and ISO classification."
  }
}
```

## File: `hypothesis_rules.json`

_The source document details bearing failure mechanisms such as false brinelling (static vibration induced dents), electrical erosion (current leakage causing craters and fluting), and spalling (material fatigue). These mechanisms are not present in the existing knowledge base, prompting the addition of three new failure modes and two hypothesis rules that map the described symptoms to the AN3‑AN10 sensor suite and envelope analysis of high‑speed bearing sensors. The document is a SKF technical report, thus a bibliography entry for it is added._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_bearing_false_brinnelling",
    "failure_mode": "false_brinnelling",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_analysis_2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "vibration"
      ],
      "conditions": [
        "static vibration present",
        "low\u2011frequency impact spikes"
      ]
    },
    "note": "Detects false\u2011brinelling using low\u2011frequency vibration signatures on the three primary bearing sensors."
  },
  {
    "id": "rule_bearing_electrical_erosion",
    "failure_mode": "electrical_erosion",
    "component": "bearing",
    "source_ids": [
      "bearing_damage_analysis_2026"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN8",
        "AN9"
      ],
      "analyses": [
        "envelope"
      ],
      "conditions": [
        "BPFO/BPFI components in envelope spectrum",
        "defect frequencies not synchronous with GMF"
      ]
    },
    "note": "Targets current\u2011leakage induced bearing damage observable in envelope analysis of high\u2011speed bearing sensors."
  }
]
```

## File: `gear_failures.json`

_The source document details bearing failure mechanisms such as false brinelling (static vibration induced dents), electrical erosion (current leakage causing craters and fluting), and spalling (material fatigue). These mechanisms are not present in the existing knowledge base, prompting the addition of three new failure modes and two hypothesis rules that map the described symptoms to the AN3‑AN10 sensor suite and envelope analysis of high‑speed bearing sensors. The document is a SKF technical report, thus a bibliography entry for it is added._

### merge `failure_modes` (+ ['false_brinnelling', 'electrical_erosion', 'spalling'])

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

## Publish

```bash
py -m src.gearbox_analyst knowledge publish --proposal 2026-06-12T06-24-29
```
