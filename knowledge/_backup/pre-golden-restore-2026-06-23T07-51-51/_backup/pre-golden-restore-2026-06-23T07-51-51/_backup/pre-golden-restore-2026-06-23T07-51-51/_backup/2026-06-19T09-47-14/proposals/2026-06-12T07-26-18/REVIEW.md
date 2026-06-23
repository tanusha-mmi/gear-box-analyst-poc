# Knowledge compile proposal — review

**Proposal ID:** `2026-06-12T07-26-18`
**Created:** 2026-06-12T07:26:18.510526+00:00

## Source documents

- `envelope analysis.pdf` (hash `36f6f86b…`)
- `ISO-20816-1-2016.pdf` (hash `bc71abc7…`)
- `ISO-20816-2-2017.pdf` (hash `a39fa16d…`)
- `ISO-20816-3-2022.pdf` (hash `8558fe96…`)
- `ISO-20816-4-2018.pdf` (hash `14aec729…`)
- `ISO-20816-5-2018.pdf` (hash `d4056b12…`)
- `ISO-20816-8-2018.pdf` (hash `a976e218…`)
- `ISO-20816-9-2020.pdf` (hash `4b4c637f…`)
- `order tracking.pdf` (hash `e87ec399…`)
- `pdfcoffee.com_vibration-analysis-cat-1-pdf-free.pdf` (hash `b1ba19f8…`)
- `SpectralKurtosisTheoryAReviewthroughSimulations--GJRE-Vol.XV-Issue.6.pdf` (hash `e785b1f9…`)
- `toaz.info-vibration-analysis-pr_debb469dc6c2491c554d4c9c72b86176.pdf` (hash `32874588…`)
- `Vibration.pdf` (hash `4df57f4e…`)

## Errors

- ISO-20816-5-2018.pdf (6/13): Stream has ended unexpectedly
- ISO-20816-8-2018.pdf (7/13): Stream has ended unexpectedly
- order tracking.pdf (9/13): Expecting ',' delimiter: line 41 column 7 (char 1116)
- pdfcoffee.com_vibration-analysis-cat-1-pdf-free.pdf (10/13): cryptography>=3.1 is required for AES algorithm

## Proposed changes

## File: `hypothesis_rules.json`

_The envelope analysis PDF demonstrates that envelope analysis reliably reveals bearing characteristic frequencies (e.g., RPFO, BPFI) in the envelope spectrum, confirming its effectiveness for bearing fault detection and justifying an increased evidence weight for the 'envelope_bearing_peak' factor._

### merge `evidence_weights` (+ ['envelope_bearing_peak'])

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
  "physics_frequency_match": 0.5,
  "baseline_exceeded": 0.4,
  "teardown_correlation": 0.2,
  "envelope_bearing_peak": 0.85,
  "ser_above_threshold": 0.8
}
```

## File: `sources_bibliography.json`

_The ISO 20816-1:2016 document provides the official standard title, publication year (2016), and a stable URL for reference, which are added to the bibliography as a new source entry._

### merge `sources` (+ ['ISO_20816_1_2016'])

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

## File: `sources_bibliography.json`

_The ISO‑20816‑2:2017 standard provides the definitive evaluation zone boundaries, ALARM and TRIP setting methodology, and measurement procedures for vibration of bearing housings, thrust bearings and rotating shafts of large gas/steam turbines and generators. Adding this source to the bibliography supplies the authoritative reference for the vibration criteria used in hypothesis rules and evidence weighting._

### merge `sources` (+ ['ISO_20816-2_2017'])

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

## File: `sources_bibliography.json`

_The source document (ISO‑20816‑3‑2022) defines the scope, classification, measurement procedures, and evaluation criteria for vibration of industrial machines, including gear‑staged equipment, and is therefore a necessary bibliographic entry for the knowledge base._

### merge `sources` (+ ['ISO-20816-3-2022'])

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

## File: `sources_bibliography.json`

_ISO 20816‑4:2018 defines quantitative RMS vibration limits for non‑rotating parts (bearing housings/pedestals) in zones A‑D (Table A.1) and introduces ALARM and TRIP limits with a 25 % margin and a “trip multiplier” for transient conditions. These facts support the addition of a bibliography entry, a hypothesis rule that flags RMS values above the zone B/C boundary (9 mm/s) as indicative of bearing damage, a new failure mode describing bearing‑clearance exceedance, and a disambiguation matrix separating steady‑state from transient vibration contexts._

### merge `sources` (+ ['ISO_20816_4_2018'])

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

## File: `hypothesis_rules.json`

_ISO 20816‑4:2018 defines quantitative RMS vibration limits for non‑rotating parts (bearing housings/pedestals) in zones A‑D (Table A.1) and introduces ALARM and TRIP limits with a 25 % margin and a “trip multiplier” for transient conditions. These facts support the addition of a bibliography entry, a hypothesis rule that flags RMS values above the zone B/C boundary (9 mm/s) as indicative of bearing damage, a new failure mode describing bearing‑clearance exceedance, and a disambiguation matrix separating steady‑state from transient vibration contexts._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_iso_zone_exceedance",
    "failure_mode": "bearing_damage",
    "component": "bearing_housing",
    "source_ids": [
      "ISO_20816_4_2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "RMS velocity > 9\u202fmm/s (zone B/C boundary) for non\u2011rotating parts under steady\u2011state rated speed"
      ]
    },
    "note": "Based on the evaluation zone boundaries given in Annex\u202fA (Table\u202fA.1) of ISO\u202f20816\u20114:2018."
  },
  {
    "id": "rule_modulation_sidebands_gear",
    "failure_mode": [
      "scuffing",
      "fretting_corrosion",
      "polishing_wear"
    ],
    "component": "planetary_stage_gear_set",
    "source_ids": [
      "toaz_vibration_analysis"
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
        "sidebands present around gear mesh frequency indicating modulation"
      ]
    },
    "note": "Based on description of modulation in gearboxes where gear mesh frequency is modulated by rotor speed, producing sidebands."
  }
]
```

## File: `hypothesis_rules.json`

_ISO 20816‑4:2018 defines quantitative RMS vibration limits for non‑rotating parts (bearing housings/pedestals) in zones A‑D (Table A.1) and introduces ALARM and TRIP limits with a 25 % margin and a “trip multiplier” for transient conditions. These facts support the addition of a bibliography entry, a hypothesis rule that flags RMS values above the zone B/C boundary (9 mm/s) as indicative of bearing damage, a new failure mode describing bearing‑clearance exceedance, and a disambiguation matrix separating steady‑state from transient vibration contexts._

### merge `disambiguation_matrix` (+ ['vibration_condition'])

**Before:**
```json
{
  "scuffing_vs_polishing_wear": {
    "favor_scuffing": [
      "SER > 1.0",
      "sharp GMF harmonic growth",
      "sideband count increase"
    ],
    "favor_polishing": [
      "slow broadband drift",
      "stable crest factor",
      "gradual RMS only"
    ]
  },
  "gear_vs_bearing": {
    "favor_gear": [
      "GMF and sidebands at stage mesh frequency"
    ],
    "favor_bearing": [
      "BPFO/BPFI in envelope spectrum",
      "non-synchronous to GMF"
    ]
  }
}
```

**After (proposed):**
```json
{
  "scuffing_vs_polishing_wear": {
    "favor_scuffing": [
      "SER > 1.0",
      "sharp GMF harmonic growth",
      "sideband count increase"
    ],
    "favor_polishing": [
      "slow broadband drift",
      "stable crest factor",
      "gradual RMS only"
    ]
  },
  "gear_vs_bearing": {
    "favor_gear": [
      "GMF and sidebands at stage mesh frequency"
    ],
    "favor_bearing": [
      "BPFO/BPFI in envelope spectrum",
      "non-synchronous to GMF"
    ]
  },
  "vibration_condition": {
    "favor_a": [
      "steady\u2011state operation",
      "zone A/B limits not exceeded"
    ],
    "favor_b": [
      "transient operation",
      "trip multiplier applied to ALARM/TRIP limits"
    ]
  }
}
```

## File: `gear_failures.json`

_ISO 20816‑4:2018 defines quantitative RMS vibration limits for non‑rotating parts (bearing housings/pedestals) in zones A‑D (Table A.1) and introduces ALARM and TRIP limits with a 25 % margin and a “trip multiplier” for transient conditions. These facts support the addition of a bibliography entry, a hypothesis rule that flags RMS values above the zone B/C boundary (9 mm/s) as indicative of bearing damage, a new failure mode describing bearing‑clearance exceedance, and a disambiguation matrix separating steady‑state from transient vibration contexts._

### merge `failure_modes` (+ ['bearing_clearance_exceeded'])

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

## File: `sources_bibliography.json`

_The ISO 20816‑9:2020 standard provides the authoritative definitions of measurement instrumentation, frequency ranges, permissible errors, calibration procedures, evaluation zones, and vibration rating tables for gear units, which constitute a new bibliographic source for the knowledge base._

### merge `sources` (+ ['ISO_20816-9_2020'])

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

## File: `sources_bibliography.json`

_The source document presents the fundamental properties of spectral kurtosis, including quantitative values for different signal types (e.g., SK = –1 for constant‑amplitude sinusoid, SK = 0 for stationary Gaussian noise, SK = –0.2 for uniformly distributed random amplitude, SK = 1 for Gaussian random amplitude, SK = 0 for Rayleigh amplitude). This factual information justifies adding a new bibliography entry for the 2015 review paper._

### merge `sources` (+ ['spectral_kurtosis_review_2015'])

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

## File: `sources_bibliography.json`

_The source document provides a detailed explanation of modulation effects in rotating machinery, stating that gear mesh frequency can be modulated by rotor speed, creating sidebands. This supports adding a hypothesis rule linking sideband patterns around gear mesh frequency to gear surface damage modes such as scuffing, fretting corrosion, and polishing wear. The document also serves as a general vibration reference, warranting a bibliography entry._

### merge `sources` (+ ['toaz_vibration_analysis'])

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

## File: `hypothesis_rules.json`

_The source document provides a detailed explanation of modulation effects in rotating machinery, stating that gear mesh frequency can be modulated by rotor speed, creating sidebands. This supports adding a hypothesis rule linking sideband patterns around gear mesh frequency to gear surface damage modes such as scuffing, fretting corrosion, and polishing wear. The document also serves as a general vibration reference, warranting a bibliography entry._

### append to `hypothesis_rules`

```json
[
  {
    "id": "rule_iso_zone_exceedance",
    "failure_mode": "bearing_damage",
    "component": "bearing_housing",
    "source_ids": [
      "ISO_20816_4_2018"
    ],
    "confidence_if_matched": "medium",
    "evidence_pattern": {
      "sensors": [
        "AN3",
        "AN4",
        "AN10"
      ],
      "analyses": [
        "rms"
      ],
      "conditions": [
        "RMS velocity > 9\u202fmm/s (zone B/C boundary) for non\u2011rotating parts under steady\u2011state rated speed"
      ]
    },
    "note": "Based on the evaluation zone boundaries given in Annex\u202fA (Table\u202fA.1) of ISO\u202f20816\u20114:2018."
  },
  {
    "id": "rule_modulation_sidebands_gear",
    "failure_mode": [
      "scuffing",
      "fretting_corrosion",
      "polishing_wear"
    ],
    "component": "planetary_stage_gear_set",
    "source_ids": [
      "toaz_vibration_analysis"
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
        "sidebands present around gear mesh frequency indicating modulation"
      ]
    },
    "note": "Based on description of modulation in gearboxes where gear mesh frequency is modulated by rotor speed, producing sidebands."
  }
]
```

## File: `sources_bibliography.json`

_The source document provides the ISO 10816-21 standard details for onshore wind turbines with gearbox, which were not previously present in the knowledge base. Adding this standard as a bibliography entry enables future hypothesis rules and evidence weighting to reference the appropriate vibration limits for this equipment class._

### merge `sources` (+ ['iso10816_21'])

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

## Publish

```bash
py -m src.gearbox_analyst knowledge publish --proposal 2026-06-12T07-26-18
```
