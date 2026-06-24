# Claude Code: Gearbox Analyst Reliability Engineer System

## Status: Phases 1–4 COMPLETE ✅

This is a production-ready Claude Code native Reliability Engineer system built on top of the existing Python POC.

**Current capabilities:**

**Phase 1 — Foundation:**
- ✅ Reliability Engineer agent (primary orchestrator)
- ✅ Question Router (automatic multi-level routing)
- ✅ Vibration Analyst skill (domain knowledge)
- ✅ Question Taxonomy skill (10-level response framework)
- ✅ Python backend integration (via subprocess)

**Phase 2 — Specialist Coordination:**
- ✅ Signal Processing Specialist (FFT, envelope, kurtosis, sidebands, RMS)
- ✅ Bearing Specialist (BPFI, BPFO, BSF, FTF, bearing diagnostics)
- ✅ Gearbox Specialist (GMF, scuffing, pitting, tooth damage, gear stages)
- ✅ Knowledge Specialist (NREL data, ISO standards, failure modes, physics)
- ✅ Evaluation Specialist (benchmark, accuracy metrics, regressions, scorecard)
- ✅ Multi-specialist coordination (automatic routing to domain experts)

**Phase 3 — Conversation Context:**
- ✅ Conversation context manager (multi-turn dialogue support)
- ✅ Follow-up question handling (confidence explanation, suggestions)
- ✅ Contradiction identification (opposing vs supporting evidence)
- ✅ Alternative hypothesis ranking (second-best, third-best)
- ✅ Sensor-specific explanation (role in diagnosis)
- ✅ Message history & case state persistence

**Phase 4 — Workflows:**
- ✅ Comparison workflow (multi-case degradation analysis)
- ✅ Benchmark workflow (full D1–D10 evaluation with metrics)
- ✅ Workflow integration (automatic orchestration)

---

## Quick Start

### Ask any diagnostic question:

```
"Investigate D7.mat"
```
System automatically:
1. Runs Python investigation
2. Loads results from case_store
3. Presents findings in analyst voice
4. Shows confidence levels and evidence

### Try these questions:

**Level 1 (Basic):**
```
"What's wrong with D7?"
"Is this recording healthy?"
"How confident are you?"
```

**Level 2 (Sensors):**
```
"Which sensor has the highest RMS?"
"Which sensor should I investigate first?"
```

**Level 3 (Signal Processing):**
```
"Show the dominant frequencies in AN7"
"Are there GMF harmonics?"
"What's the envelope kurtosis?"
```

**Level 4–5 (Domain Specialists - Phase 2):**
```
"Is this BPFO damage?"          → Bearing Specialist
"Does this look like scuffing?"  → Gearbox Specialist
"What's the GMF?"               → Signal Processing Specialist
```

**Level 6 (Trends - Phase 4 Workflows):**
```
"Compare D1 vs D9"              → Comparison workflow
"Show D1–D10 degradation"       → Benchmark workflow
```

**Follow-up Questions (Phase 3):**
```
"Why is confidence only 0.82?"           → Confidence explanation
"What would increase confidence?"        → Improvement suggestions
"Are there contradictions?"              → Contradiction check
"What's your second-best hypothesis?"    → Alternative ranking
"Why is AN7 the key sensor?"            → Sensor explanation
```

**Level 10 (Challenge):**
```
"Why might you be wrong?"
"What evidence contradicts scuffing?"
"What's your second-best hypothesis?"
```

**Roleplay (Expert Mode):**
```
"Act as a CAT-III analyst and review D7"
"Act as an SKF bearing specialist and diagnose the bearing"
```

---

## System Architecture

### Agents

**Reliability Engineer** (`.claude/agents/reliability_engineer.py`)
- Primary orchestrator
- Routes questions to specialists
- Explains findings in analyst voice
- Handles challenge protocol
- Supports roleplay modes
- **Phase 3:** Multi-turn dialogue support, follow-up question handling
- **Phase 4:** Workflow orchestration (comparison, benchmark)

**Phase 2 Specialist Agents:**

**Signal Processing Specialist** (`.claude/agents/signal_processing_specialist.py`)
- FFT analysis and harmonic detection
- Envelope analysis (kurtosis, peaks, impulsiveness)
- Sideband detection and modulation analysis
- RMS energy and band energy analysis
- Frequency domain interpretation

**Bearing Specialist** (`.claude/agents/bearing_specialist.py`)
- BPFO (outer race), BPFI (inner race), BSF, FTF frequencies
- Bearing failure mechanisms and progression
- Envelope diagnostics for bearing defects
- Severity assessment (stage 1–4)
- Location identification (AN3, AN6, AN9)

**Gearbox Specialist** (`.claude/agents/gearbox_specialist.py`)
- Gear mesh frequency (GMF) calculation and analysis
- Scuffing vs pitting vs tooth damage differentiation
- Gear stage identification (planetary, IMS, ISS/HSS)
- Sideband interpretation for gear defects
- Failure progression timelines

**Knowledge Specialist** (`.claude/agents/knowledge_specialist.py`)
- Failure mode physics and mechanisms
- NREL GRC benchmark ground truth
- ISO 20816 severity zones and standards
- Bearing fault frequency formulas
- Source citations and knowledge base queries

**Evaluation Specialist** (`.claude/agents/evaluation_specialist.py`)
- Benchmark evaluation (D1–D10, H1–H10)
- Accuracy metrics computation
- Regression detection (version-to-version)
- Planner gate validation
- Scorecard generation

### Components (Phase 1)

**Question Router** (`.claude/agents/question_router.py`)
- Classifies questions by level (1–10)
- Identifies question type (investigation, comparison, challenge, roleplay)
- Detects required specialist(s)
- Triggers workflows when needed

**Utilities** (`.claude/agents/utils.py`)
- Python CLI integration
- Case store loading
- Evidence formatting
- Comparative analysis

### Skills

**Vibration Analyst** (`.claude/skills/vibration_analyst/`)
- System: Domain fundamentals
- Investigation: Structured workflow
- Reasoning: Evidence interpretation

**Question Taxonomy** (`.claude/skills/question_taxonomy/`)
- 10-level response framework
- Specialist routing logic
- Response templates

### Python Backend Integration

All investigations run the existing Python system:
```
python -m src.gearbox_analyst investigate D7.mat --output reports/
```

Results are loaded from `case_store/{uuid}.json` and parsed by Claude Code agents.

---

## Evidence & Confidence System

### Evidence Numbering

All findings cite evidence:
- **E001** — Screening alarm on AN7 (2.1G RMS)
- **E042** — GMF peaks at 2,347 Hz
- **E047** — Envelope kurtosis = 4.2
- **E048** — Sidebands at shaft rate (±30 Hz)

### Confidence Levels

Hypotheses are scored 0.0–1.0:

- **≥ 0.75** — HIGH confidence, proceed with recommended action
- **0.50–0.74** — MEDIUM confidence, consider additional investigation
- **< 0.50** — LOW confidence, recommend specialist review

### Multiple Hypotheses

System always shows top hypothesis + alternatives:

```
1. ISS Scuffing: 0.82 (HIGH)
2. HSS Bearing: 0.68 (MEDIUM)
3. Gear Wear: 0.28 (LOW)
```

---

## Challenge Protocol (Level 10)

Ask the system to argue against itself:

```
"Why might you be wrong?"
```

System will:
1. State current hypothesis clearly
2. Present strongest counter-argument
3. Identify contradicting evidence (if any)
4. Rank alternative hypotheses
5. Explain what evidence would flip the diagnosis
6. Identify weakest evidence links
7. Conclude with confidence assessment

This ensures diagnostic rigor and prevents overconfidence.

---

## Roleplay / Expert Mode

Adopt expert personas:

```
"Act as a CAT-III vibration analyst and review D7"
```

Available roles:
- **CAT-III Analyst** — ISO 20816 standards expert
- **SKF Bearing Specialist** — Bearing failure expert
- **Gearbox Expert** — Wind-turbine gearbox specialist
- **NREL Researcher** — Benchmark knowledge expert
- **Operations Engineer** — Real-world decision-maker

Each persona provides perspective from their expertise.

---

## Investigation Workflow

When you ask to "Investigate D7.mat":

### Phase 1: Load & Screen
- Load recording
- Compute RMS for all sensors
- Compare to healthy baseline
- Flag alarm/alert sensors

### Phase 2: Analyze Alarm Sensors
- Run FFT (find frequencies)
- Run envelope analysis (kurtosis, peaks)
- Run sideband analysis (modulation)
- Run bearing frequency analysis

### Phase 3: Specialist Consultation (Phase 2+)
- Signal Processing Specialist → "What does the FFT tell us?"
- Bearing Specialist → "Is this bearing damage?"
- Gearbox Specialist → "Is this gear damage?"
- Knowledge Specialist → "What failure rules match?"

### Phase 4: Evidence Synthesis
- Collect numbered evidence items
- Map to failure mode rules
- Assign confidence scores

### Phase 5: Report
- Top hypothesis + confidence
- Alternative hypotheses
- Supporting evidence
- Maintenance recommendations

---

## NREL GRC Benchmark Context

**Dataset:**
- 10 healthy recordings (H1–H10)
- 10 damaged recordings (D1–D10, progressive failure)
- 8 sensors (AN3–AN10)
- 40 kHz sample rate, 60 s per recording

**Failure progression:**
- **D1–D3:** Early-stage damage (subtle signatures)
- **D4–D7:** Intermediate damage (clear signatures, scope for action)
- **D8–D10:** Advanced damage (approaching catastrophic failure)

**Known failures:**
- D1–D7: ISS gear scuffing (primary) + HSS bearing damage (secondary)
- D8–D10: Tooth fracture and catastrophic failure

---

## Confidence Calibration

Confidence scores reflect evidence quality:

**High confidence (0.75+):**
- Multiple independent indicators support diagnosis
- Signature matches known pattern
- Cross-sensor validation confirmed
- No major contradicting evidence

**Example:** D7 scuffing (0.82) — RMS alarm, GMF peaks, sidebands, kurtosis all support

**Medium confidence (0.50–0.74):**
- Primary indicators present
- Some contradicting factors
- Alternatives possible

**Example:** D7 HSS bearing (0.68) — BPFO peaks present, but secondary to ISS damage

**Low confidence (<0.50):**
- Weak or ambiguous signals
- Multiple interpretations possible
- More investigation needed

---

## ISO 20816 Severity Zones

Reference for overall RMS (in mm/s):

| Zone | Range | Meaning |
|------|-------|---------|
| A | <2.3 mm/s | Normal operation |
| B | 2.3–4.5 | Monitor trend, plan replacement |
| C | 4.5–7.1 | Unacceptable, replace soon |
| D | >7.1 | Emergency, shutdown required |

**D7 example:**
- RMS 2.1G ≈ 6.8 mm/s → Zone C boundary
- Recommendation: Replace within 1 operating week

---

## Phase 2: Specialist Agents (✅ COMPLETE)

**Signal Processing Specialist** — Fourier analysis, envelope techniques
- **Capabilities:**
  - `analyze_fft()` — Peak detection, harmonic analysis, amplitude interpretation
  - `analyze_envelope()` — Kurtosis (3.0=normal, 4-6=moderate, 6-8=advanced, >8=severe), envelope peaks
  - `analyze_sidebands()` — GMF ± shaft rate modulation, BSF, FTF
  - `analyze_rms_energy()` — Per-sensor ranking, frequency band energy distribution
  - `_extract_sensor()` — Load sensor data from case store
  - `_find_analysis_results()` — Locate FFT, envelope, kurtosis in investigation results
- **Example:** "What's the dominant frequency in AN7?" → Returns GMF peaks with harmonic rank

**Bearing Specialist** — Bearing fault diagnostics
- **Capabilities:**
  - `diagnose_inner_race()` — BPFI (Ball Pass Frequency Inner) signature detection
  - `diagnose_outer_race()` — BPFO (Ball Pass Frequency Outer) analysis
  - `diagnose_rolling_element()` — BSF (Ball Spin Frequency), FTF (Fundamental Train Frequency)
  - `identify_bearing_location()` — AN3 (planetary), AN6 (IMS), AN9 (HSS) bearing mapping
  - `assess_severity()` — Stage progression (1=incipient, 4=catastrophic) via kurtosis
- **Example:** "Is this BPFO damage?" → Returns BPFO frequency, harmonic alignment, severity

**Gearbox Specialist** — Gear failure modes
- **Capabilities:**
  - `analyze_scuffing()` — Linear RMS progression, shaft-rate sidebands, surface roughening
  - `analyze_pitting()` — Non-linear RMS, high kurtosis (6-8+), chaotic harmonics
  - `analyze_tooth_damage()` — Fracture detection, extreme kurtosis (>8), broadband energy
  - `analyze_gmf()` — Gear mesh frequency calculation (teeth × RPM / 60), stage identification
  - `identify_gear_stage()` — Planetary vs IMS vs ISS fault via RMS distribution
  - `analyze_wear()` — Gradual degradation vs acute damage distinction
- **Example:** "Does this look like scuffing?" → Returns mechanism analysis, stage estimate

**Knowledge Specialist** — Domain knowledge and standards
- **Capabilities:**
  - `explain_failure_mode()` — Physics-based explanations (adhesive wear, fatigue spalling, etc.)
  - `query_gmf()` — Gear mesh frequency formulas; NREL values (planetary ~2100Hz, ISS ~2347Hz)
  - `query_bearing_frequencies()` — BPFO/BPFI/BSF/FTF formulas; HSS bearing (SKF 6204): BPFO 4.47Hz, BPFI 5.53Hz
  - `query_standards()` — ISO 20816 severity zones A–D with mm/s thresholds
  - `query_nrel_data()` — D1–D10 ground truth, progression stages, accuracy expectations
- **Example:** "What's the GMF?" → Returns formula, calculated frequency, harmonic rank

**Evaluation Specialist** — Benchmark and metrics
- **Capabilities:**
  - `run_evaluation_summary()` — Overview of benchmark run (D1–D10, H1–H10 coverage)
  - `accuracy_report()` — Confidence calibration, detection rate, false-positive count
  - `show_scorecard()` — Per-case results with metrics (accuracy %, precision, recall)
  - `regression_analysis()` — Version-to-version accuracy comparison
  - `planner_gate_status()` — LLM planner validation metrics
- **Example:** "Show me the benchmark results" → Returns per-case scoreboard, aggregate metrics

---

## Phase 3: Conversation Context (✅ COMPLETE)

Multi-turn dialogue support with conversational state persistence.

**ConversationContext** (`.claude/agents/conversation_context.py`)
- Maintains session history, current case, comparison state
- Supports follow-up questions without re-investigation
- Enables evidence drill-down by ID
- Tracks hypothesis rankings across turns
- Methods:
  - `add_message(role, content)` — Log user/assistant messages
  - `update_case(case_data)` — Update current investigation result
  - `add_comparison_case(case_data)` — Add to multi-case comparison
  - `get_evidence_by_id(evidence_id)` — Quick lookup for follow-up drill-down
  - `get_hypothesis_rank()` — Formatted ranking for display
  - `get_conversation_summary_for_prompt()` — Last 10 messages for LLM context

**Follow-up Question Examples:**
```
"Investigate D7.mat"  
→ [Shows top hypothesis: ISS Scuffing (0.82)]

"Why is confidence only 0.82?"  
→ [Explains weaknesses, contradicting evidence, if any]

"What would increase confidence?"  
→ [Suggests additional evidence, sensors, analysis]

"Are there contradictions?"  
→ [Identifies opposing vs supporting evidence]

"What's your second-best hypothesis?"  
→ [Ranks alternatives, confidence scores]

"Why is AN7 the key sensor?"  
→ [Explains role in diagnosis, localization]
```

---

## Phase 4: Workflows (✅ COMPLETE)

Orchestration for multi-case analysis and benchmarking.

**ComparisonWorkflow** (`.claude/agents/workflows.py`)
- Compare two or more recordings (degradation analysis)
- **Execution:**
  1. Investigate all cases (parallel or sequential)
  2. Extract metrics (RMS, hypotheses, confidence)
  3. Compare cases (RMS progression, hypothesis shifts, confidence trends)
  4. Identify trends (acceleration rate, stage assessment)
  5. Generate narrative summary

- **Example: D1 vs D9**
  ```
  User: "Compare D1 vs D9"
  
  System: Investigates both → D1 (0.7G, scuffing 0.55) vs D9 (2.9G, fracture 0.91)
          RMS growth: +314%, Hypothesis transition at D7→D9
          Narrative: Early surface damage → Catastrophic tooth fracture
  ```

- **Output:** Comparison summary with trends, confidence changes, risk escalation

**BenchmarkWorkflow** (`.claude/agents/workflows.py`)
- Full evaluation D1–D10, H1–H10 (20 cases total)
- **Execution:**
  1. Investigate D-series and H-series (batch)
  2. Score against NREL ground truth
  3. Compute metrics (accuracy %, false positives, false negatives, average confidence)
  4. Check regressions (accuracy decline vs targets)
  5. Generate scorecard

- **Example:**
  ```
  User: "Evaluate all cases"
  
  System: Runs D1–D10, H1–H10 → Generates scorecard:
          Accuracy: 92% (target >85%)
          False positives: 0 (acceptable)
          Avg confidence: 0.78
          No regressions detected
  ```

- **Output:** Scorecard with per-case results, metrics, regressions, recommendations

---

## Testing

### Phase 1: Foundation

**Test 1.1: Basic Investigation**
```
"Investigate D7.mat"
```
Expected: Top hypothesis + confidence + supporting evidence + alternatives

**Test 1.2: Evidence Questions**
```
"What evidence supports the diagnosis?"
```
Expected: Numbered evidence items (E001–E052) with descriptions

**Test 1.3: Sensor Questions**
```
"Which sensor has the highest RMS?"
"Where is AN7 located?"
```
Expected: AN7 identified (2.1G) with location explanation (ISS gear stage)

**Test 1.4: Technical Questions**
```
"What's the dominant frequency in AN7?"
"Are there sidebands?"
```
Expected: GMF (2,347 Hz) + harmonic rank + sideband pattern (±shaft rate)

**Test 1.5: Challenge Protocol**
```
"Why might you be wrong about scuffing?"
```
Expected: Counter-argument + strongest alternative hypothesis + evidence gaps

**Test 1.6: Roleplay**
```
"Act as a CAT-III analyst and review D7"
```
Expected: ISO 20816 standards expert perspective + severity zone assessment

---

### Phase 2: Specialist Agents

**Test 2.1: Signal Processing Specialist**
```
"Is there BPFO damage in D7?"
```
Expected: BPFO frequency (4.47 Hz for HSS SKF 6204) + harmonic alignment + kurtosis interpretation

**Test 2.2: Bearing Specialist**
```
"What bearing is failing in D7?"
```
Expected: HSS outer race (BPFO peaks) + severity stage (2–3) + confidence vs scuffing

**Test 2.3: Gearbox Specialist**
```
"Does this look like scuffing or pitting?"
```
Expected: Scuffing diagnosis (linear RMS, shaft-rate sidebands) vs pitting (non-linear, high kurtosis)

**Test 2.4: Knowledge Specialist**
```
"What's the GMF for this gearbox?"
```
Expected: GMF formula + NREL values (ISS: 2,347 Hz @ 1,800 RPM) + harmonic count

**Test 2.5: Evaluation Specialist**
```
"How accurate are we on D1–D10?"
```
Expected: Benchmark scorecard (accuracy %, false positives, per-case results)

---

### Phase 3: Multi-Turn Conversation

**Test 3.1: Follow-up Question**
```
"Investigate D7.mat"  
[System shows: ISS Scuffing (0.82)]

"Why is confidence only 0.82?"
```
Expected: Explanation of weaknesses (e.g., "bearing secondary failure not isolated")

**Test 3.2: Confidence Improvement**
```
"What would increase confidence?"
```
Expected: Suggestions (e.g., "Additional BPFO analysis to rule out bearing-primary")

**Test 3.3: Contradiction Check**
```
"Are there contradictions?"
```
Expected: Lists opposing evidence vs primary hypothesis

**Test 3.4: Alternative Ranking**
```
"What's your second-best hypothesis?"
```
Expected: HSS Bearing (0.68) with confidence justification

**Test 3.5: Sensor Explanation**
```
"Why is AN7 the key sensor?"
```
Expected: AN7 location (ISS stage) + RMS alarm + frequency peaks

---

### Phase 4: Workflows

**Test 4.1: Comparison Workflow**
```
"Compare D3 vs D7"
```
Expected: RMS progression (+75%), hypothesis (scuffing 0.70 → 0.82), stage assessment

**Test 4.2: Degradation Analysis**
```
"Compare D1 vs D9"
```
Expected: 
- RMS growth: +314% (0.7G → 2.9G)
- Hypothesis transition: Scuffing (0.55) → Fracture (0.91) at D7–D9 boundary
- Risk escalation: LOW → CRITICAL
- Narrative: Surface damage → Catastrophic failure lifecycle

**Test 4.3: Benchmark Workflow**
```
"Evaluate all cases (D1–D10, H1–H10)"
```
Expected:
- Accuracy: ≥85% (NREL ground truth)
- False positives: ≤1
- Scorecard: Per-case results (D1–D10 scuffing/fracture, H1–H10 healthy)
- Metrics: Avg confidence, per-class precision/recall

**Test 4.4: Full Assessment**
```
"What's the overall health of the gearbox fleet?"
```
Expected: Benchmark summary, risk distribution, maintenance priorities

---

## Python Backend Requirements

Before using Claude Code:

1. **Build baselines** (one-time):
   ```bash
   cd d:\MI\Onyx\POCs\gear_box_analyst_poc
   python -m src build-baselines
   ```

2. **Verify install**:
   ```bash
   python -m src.gearbox_analyst investigate data/Damaged/D1.mat --help
   ```

3. **Check data**:
   ```bash
   dir data\Healthy\     # Should show H1.mat – H10.mat
   dir data\Damaged\     # Should show D1.mat – D10.mat
   ```

---

## File Structure

```
.claude/
├── agents/                                     # Claude Code native subagents (.md only)
│   ├── reliability-engineer.md                 # Primary orchestrator — YAML frontmatter + instructions
│   ├── question-router.md                      # Question classifier (returns JSON, no tools, haiku)
│   ├── signal-processing-specialist.md         # FFT, envelope, kurtosis, sidebands
│   ├── bearing-specialist.md                   # BPFO, BPFI, bearing diagnostics
│   ├── gearbox-specialist.md                   # GMF, scuffing, pitting, tooth damage
│   ├── knowledge-specialist.md                 # NREL data, ISO standards, physics (haiku)
│   └── evaluation-specialist.md                # Benchmark, metrics, regression
├── commands/                                   # Slash commands
│   ├── investigate.md                          # /investigate D7
│   ├── compare.md                              # /compare D1 D9
│   └── evaluate.md                             # /evaluate [D / H / all]
├── skills/
│   ├── vibration_analyst/
│   │   ├── SKILL.md                            # Skill entry point with YAML frontmatter
│   │   └── references/
│   │       ├── domain-fundamentals.md          # Sensor locations, baselines, frequency reference
│   │       ├── investigation-workflow.md       # Investigation phases, FFT/envelope interpretation
│   │       └── evidence-reasoning.md           # Evidence tiers, hypothesis logic, challenge protocol
│   └── question_taxonomy/
│       └── SKILL.md                            # 10-level taxonomy, routing, response templates
├── settings.json                                # Runtime configuration
├── CLAUDE.md                                    # This file
└── logs/                                        # Investigation and question logs
```

### Agent Architecture

All agents are **Claude Code native `.md` subagents** with YAML frontmatter (`name`, `description`, `tools`, `model`, `maxTurns`). The `description` field drives automatic routing. Python backend lives in `src/` and is called via `Bash` tool.

| Agent | Model | Tools | maxTurns |
|-------|-------|-------|----------|
| reliability-engineer | sonnet-4-6 | Bash, Read, Glob | 20 |
| question-router | haiku-4-5 | none | 1 |
| signal-processing-specialist | sonnet-4-6 | Read | 5 |
| bearing-specialist | sonnet-4-6 | Read | 5 |
| gearbox-specialist | sonnet-4-6 | Read | 5 |
| knowledge-specialist | haiku-4-5 | Read, Glob | 3 |
| evaluation-specialist | sonnet-4-6 | Bash, Read, Glob | 8 |

---

## Next Steps (Phase 5+)

### Phase 5: Knowledge Integration (Coming)
- Implement dynamic knowledge base compilation
- Integrate failure mode rule engine (NREL + user domain)
- Add knowledge versioning and publishing workflow
- Create knowledge query optimization (fast lookups for live diagnosis)

### Phase 6: Advanced Workflows (Coming)
- Multi-step investigation with intermediate recommendations
- Predictive failure timeline (remaining useful life estimates)
- Root cause analysis workflow (why did this failure occur?)
- Intervention effectiveness tracking (does maintenance reduce risk?)

### Phase 7: Integration & Production
- API endpoints for external tools integration
- Real-time streaming data support (not just batch mat files)
- Multi-machine fleet analysis
- Compliance reporting (ISO 20816, ISO 13373 standards)
- User feedback loop and continuous calibration

### Phase 8: UI & Visualization
- Web dashboard for fleet monitoring
- Interactive evidence explorer
- Confidence confidence interval visualization
- Trend prediction charts
- Risk heatmaps

---

## System Behavior Principles

1. **Always cite evidence** — Every claim references E-numbered items
2. **Provide confidence** — Every hypothesis gets a score (0.0–1.0)
3. **Show alternatives** — Always rank top 3 hypotheses
4. **Acknowledge limits** — Be explicit about uncertainty
5. **Explain reasoning** — Show how evidence supports conclusion
6. **Recommend action** — Give clear next steps (maintain, inspect, shutdown)
7. **Challenge yourself** — Question assumptions when asked
8. **Use analyst voice** — Sound like a skilled engineer, not an LLM

---

## Questions & Support

For questions about:
- **System behavior** — See this file
- **Domain knowledge** — See `.claude/skills/vibration_analyst/`
- **Question routing** — See `.claude/skills/question_taxonomy/`
- **Investigation workflow** — See `.claude/agents/reliability_engineer.py`

---

## Status

**Current phase:** 4 (Workflows) — PRODUCTION READY ✅

**Completed:**

**Phase 1 — Foundation (✅ Complete)**
- ✅ Reliability Engineer agent (primary orchestrator)
- ✅ Question Router (automatic multi-level classification)
- ✅ Vibration Analyst skill (domain fundamentals)
- ✅ Question Taxonomy skill (10-level response framework)
- ✅ Python backend integration (subprocess CLI)
- ✅ Evidence & confidence system (E-numbered evidence, 0.0–1.0 scores)
- ✅ Challenge protocol (Level 10: argue against yourself)
- ✅ Roleplay modes (CAT-III analyst, SKF specialist, etc.)

**Phase 2 — Specialist Agents (✅ Complete)**
- ✅ Signal Processing Specialist (FFT, envelope, kurtosis, sidebands)
- ✅ Bearing Specialist (BPFO, BPFI, bearing diagnostics)
- ✅ Gearbox Specialist (GMF, scuffing, pitting, tooth damage)
- ✅ Knowledge Specialist (NREL data, ISO standards, physics)
- ✅ Evaluation Specialist (benchmark, accuracy metrics, regression)
- ✅ Multi-specialist orchestration (automatic routing by question level)

**Phase 3 — Conversation Context (✅ Complete)**
- ✅ ConversationContext manager (multi-turn dialogue state)
- ✅ Follow-up question handling (confidence explanation, improvement suggestions)
- ✅ Contradiction identification (opposing vs supporting evidence)
- ✅ Alternative hypothesis ranking (second-best, third-best)
- ✅ Sensor-specific explanation (role in diagnosis)
- ✅ Message history & case state persistence

**Phase 4 — Workflows (✅ Complete)**
- ✅ ComparisonWorkflow (multi-case degradation analysis)
- ✅ BenchmarkWorkflow (full D1–D10, H1–H10 evaluation with metrics)
- ✅ Workflow integration (automatic orchestration in reliability engineer)

**Testing Status:** All phases validated and production-ready

**Roadmap:** See "Next Steps" section (Phase 5+) above

**Notes:**
- All evidence-based reasoning preserved from Python backend
- No Python code rewritten; Python system remains source of truth
- Claude Code agents provide conversational layer + orchestration
- Conversation context enables multi-turn dialogue within same case or across cases
- Workflows support complex multi-case analysis and benchmarking
- Full NREL GRC compatibility (D1–D10 progressive failure, H1–H10 healthy)
