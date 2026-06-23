# Knowledge compile proposal — review

**Proposal ID:** `2026-06-19T09-13-11`
**Created:** 2026-06-19T09:13:11.014352+00:00

## Source documents

- `55207-2012-05GRCPhase1and2Overview.pdf` (hash `86411922…`)

## Proposed changes

## File: `knowledge_graph.json`

_The document provides explicit observations of non‑torque loads (bending moments, thrust) and their measured effects on gear tooth contact, bearing loads, axial motions, and load sharing. These observations were translated into nodes for components, metrics, failure modes, and sensors (AN3‑AN10) that are known from the broader diagnostic framework. Edges capture the causal relationships described in the text, and reasoning chains formalize the inference steps linking measurements to failure mechanisms, with line‑level citations for traceability._

## File: `reasoning.json`

_The document provides explicit observations of non‑torque loads (bending moments, thrust) and their measured effects on gear tooth contact, bearing loads, axial motions, and load sharing. These observations were translated into nodes for components, metrics, failure modes, and sensors (AN3‑AN10) that are known from the broader diagnostic framework. Edges capture the causal relationships described in the text, and reasoning chains formalize the inference steps linking measurements to failure mechanisms, with line‑level citations for traceability._

### merge `chains` (+ ['rule_r1', 'rule_r2', 'rule_r3'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "rule_r1": {
    "summary": "Non\u2011torque bending moments applied to the main shaft alter the tooth contact pattern in the low\u2011speed stage, creating edge loading that leads to gear tooth damage (micropitting) and reduces gearbox life.",
    "steps": [
      {
        "kind": "observation",
        "text": "Bending moments up to 180\u202fkNm were applied to simulate rotor over\u2011hung weight."
      },
      {
        "kind": "observation",
        "text": "These bending moments affect tooth contact patterns in the low\u2011speed stage."
      },
      {
        "kind": "inference",
        "text": "Altered contact patterns increase tooth edge loads, a known precursor to micropitting."
      },
      {
        "kind": "inference",
        "text": "Edge loading and micropitting shorten gearbox life."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_55207",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 141,
        "line_end": 154,
        "excerpt": "Main shaft bending loads up to 180 kNm ... Results indicated that bending moments affect tooth contact patterns in the low\u2011speed stage, which could shorten gearbox life ... The effects of bending moments on tooth load distribution ... increase tooth edge loads significantly."
      },
      {
        "source_id": "src_55207",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 335,
        "line_end": 340,
        "excerpt": "GRC results indicate that non\u2011torque loads cause increased gear tooth edge loading and unequal load sharing among planet gears."
      }
    ]
  },
  "rule_r2": {
    "summary": "Axial thrust loads generate measurable axial motion of the main shaft and carrier; excessive axial motion can cause axial load\u2011induced bearing damage when it exceeds about 10\u202f% of radial loads.",
    "steps": [
      {
        "kind": "observation",
        "text": "A thrust load of 100\u202fkN caused the main shaft to move 800\u202f\u00b5m relative to the bedplate."
      },
      {
        "kind": "observation",
        "text": "The carrier moved up to 63\u202f\u00b5m relative to the gearbox housing, comparable to the 60\u202f\u00b5m axial clearance in the planet bearings."
      },
      {
        "kind": "inference",
        "text": "Axial loads beyond ~10\u202f% of radial loads can cause end\u2011contact between rolling elements, misalignment, and bearing damage."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_55207",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 166,
        "line_end": 180,
        "excerpt": "Thrust ... 100\u202fkN thrust. The main shaft moves 800\u202f\u00b5m ... carrier moves up to 63\u202f\u00b5m ... axial clearance ... Axial loads beyond about 10\u202f% of the radial loads can cause end contact ... potentially causing unanticipated damage."
      }
    ]
  },
  "rule_r3": {
    "summary": "Unequal planetary load sharing, captured by the planetary load\u2011sharing factor, is driven by non\u2011torque loads and bearing clearance, leading to Hertzian fatigue damage in bearings.",
    "steps": [
      {
        "kind": "observation",
        "text": "Planetary load\u2011sharing factor varies with shaft rotation and deviates from the ideal value of 1.0."
      },
      {
        "kind": "observation",
        "text": "Bearing clearance disturbs the symmetry of planets, causing asymmetric bearing loads."
      },
      {
        "kind": "inference",
        "text": "Asymmetric loads increase cyclic stress on bearing races, promoting Hertzian fatigue damage."
      }
    ],
    "source_citations": [
      {
        "source_id": "src_55207",
        "document": "55207-2012-05GRCPhase1and2Overview.pdf",
        "line_start": 146,
        "line_end": 149,
        "excerpt": "Planetary load sharing factor measured ... varies with shaft rotation well beyond the ideal value of
```

## File: `sources_bibliography.json`

_The document provides explicit observations of non‑torque loads (bending moments, thrust) and their measured effects on gear tooth contact, bearing loads, axial motions, and load sharing. These observations were translated into nodes for components, metrics, failure modes, and sensors (AN3‑AN10) that are known from the broader diagnostic framework. Edges capture the causal relationships described in the text, and reasoning chains formalize the inference steps linking measurements to failure mechanisms, with line‑level citations for traceability._

### merge `sources` (+ ['src_55207'])

**Before:**
```json
{}
```

**After (proposed):**
```json
{
  "src_55207": {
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
    "url": "http://www.osti.gov/bridge"
  }
}
```

## Publish

```bash
py -m src.gearbox_analyst knowledge publish --proposal 2026-06-19T09-13-11
```
