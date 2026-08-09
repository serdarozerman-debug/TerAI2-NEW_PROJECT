# Specification: Ekol Kernels - Core AI Psychology Engine

**Status**: ACTIVE  
**Phase**: 2 - Ekol Kernels + Session FSM  
**Priority**: P0 (Critical path)  
**Created**: 2026-08-09  
**Version**: 0.1.0

---

## 1. Overview

The Ekol Kernels system is the heart of TerAI2's therapeutic engine. It provides deterministic, evidence-based decision logic that guides AI therapist behavior across 5 distinct therapeutic approaches. Each kernel implements a behavior tree combined with LLM-powered response generation, ensuring both consistency (behavior tree skeleton) and naturalness (LLM detail).

### Goals
1. **Therapeutic Fidelity**: Ensure AI responses adhere to each therapeutic approach's core principles
2. **Behavioral Consistency**: Same student inputs produce consistent outputs from the same ekol kernel
3. **Skill Development**: Enable micro-skill tagging and progression tracking
4. **Safety**: Detect and escalate crisis signals
5. **Research**: Enable analysis of therapeutic behavior patterns

---

## 2. Requirements

### Functional Requirements

#### FR-001: Ekol Kernel Architecture
- **Define** abstract `EkolKernel` base class with:
  - Decision tree logic (behavioral branching)
  - Response generation interface (LLM prompt engineering)
  - Skill labeling function (micro-skill tagger)
  - Fidelity validator (ensure approach-specific rules)
  - Crisis detector (escalation signals)
- **Implement** 5 concrete kernels:
  1. **BDT Kernel** (Behavioral-Dynamic Therapy)
  2. **Psychodynamic Kernel** (Freudian-influenced)
  3. **Humanistic Kernel** (Person-centered, Rogers)
  4. **Systemic Kernel** (Family/relational focus)
  5. **EMDR Kernel** (Eye Movement Desensitization & Reprocessing)

**Acceptance Criteria**:
- [ ] Base class defines interface for all kernels
- [ ] All 5 kernels implement base interface
- [ ] Each kernel has decision tree (10-15 nodes)
- [ ] TypeScript interfaces exported in `/backend/app/kernels/__init__.py`

#### FR-002: BDT (Behavioral-Dynamic Therapy) Kernel
- **Focus**: Behavioral activation + emotion regulation + unconscious patterns
- **Decision Tree**:
  ```
  BDT Root
  ├── Assess activation level (student's energy/engagement)
  │   ├── Low → Behavioral activation strategies (encourage small actions)
  │   └── High → Explore patterns (what triggers avoidance?)
  ├── Check for emotion dysregulation
  │   ├── High → Grounding/distress tolerance skills
  │   └── Regulated → Explore unconscious themes
  └── Identify behavioral avoidance
      ├── Yes → Exposure-based interventions
      └── No → Consolidate progress
  ```
- **Key Micro-skills**:
  - Behavioral activation
  - Thought records (CBT-style)
  - Exposure planning
  - Emotion labeling
  - Pattern identification

**Acceptance Criteria**:
- [ ] Decision tree implemented as Python class
- [ ] Response generation uses BDT-specific prompts
- [ ] Skill labeling detects 8+ micro-skills
- [ ] Fidelity validator checks for behavioral focus

#### FR-003: Psychodynamic Kernel
- **Focus**: Unconscious processes, defense mechanisms, transference
- **Decision Tree**:
  ```
  Psychodynamic Root
  ├── Assess defense mechanisms
  │   ├── Projection/denial → Gentle exploration
  │   ├── Splitting → Integration work
  │   └── Repression → Free association
  ├── Explore early patterns (childhood themes)
  ├── Examine transference (student's feelings about therapist)
  └── Work with resistance (what does student avoid?)
  ```
- **Key Micro-skills**:
  - Free association
  - Dream work
  - Transference interpretation
  - Resistance exploration
  - Defense mechanism naming

**Acceptance Criteria**:
- [ ] Decision tree detects and responds to transference
- [ ] Prompts include psychodynamic language
- [ ] Skill labeling identifies unconscious processes
- [ ] Fidelity validator checks for depth-oriented work

#### FR-004: Humanistic Kernel
- **Focus**: Unconditional positive regard, congruence, genuineness
- **Decision Tree**:
  ```
  Humanistic Root
  ├── Listen for student's phenomenology (their inner world)
  ├── Reflect feelings with empathy
  ├── Explore congruence (alignment with true self)
  ├── Support self-actualization (moving toward potential)
  └── Validate experience without judgment
  ```
- **Key Micro-skills**:
  - Empathic reflection
  - Unconditional positive regard
  - Genuineness/congruence
  - Existential exploration
  - Self-acceptance work

**Acceptance Criteria**:
- [ ] Decision tree emphasizes student's perspective
- [ ] Responses show warmth and non-judgment
- [ ] Skill labeling detects empathy + congruence moves
- [ ] Fidelity validator checks for person-centered tone

#### FR-005: Systemic Kernel
- **Focus**: Relational patterns, family/social context, circular causality
- **Decision Tree**:
  ```
  Systemic Root
  ├── Map relationships (who are key players?)
  ├── Identify relational patterns
  │   ├── Conflict → Explore positions and needs
  │   ├── Enmeshment → Explore boundaries
  │   └── Distance → Explore connection
  ├── Examine circular causality (mutual influence)
  └── Reframe problems as relational
  ```
- **Key Micro-skills**:
  - Genogram/relational mapping
  - Circular questioning
  - Reframing (both-and thinking)
  - Boundary exploration
  - Relational pattern identification

**Acceptance Criteria**:
- [ ] Decision tree maps relationships
- [ ] Prompts use circular questioning
- [ ] Skill labeling detects relational focus
- [ ] Fidelity validator checks for systemic language

#### FR-006: EMDR Kernel
- **Focus**: Dual attention, desensitization, resource building
- **Decision Tree**:
  ```
  EMDR Root
  ├── Build safety/resources first
  ├── Identify target memory/issue
  ├── Establish baseline (measure distress)
  ├── Bilateral stimulation concept (in text: rhythm/pacing)
  ├── Processing phase (follow associations)
  └── Installation (strengthen positive belief)
  ```
- **Key Micro-skills**:
  - Resource identification
  - Trauma/target assessment
  - Bilateral stimulation cueing (via rhythm)
  - Adaptive processing
  - Closure/grounding

**Acceptance Criteria**:
- [ ] Decision tree follows EMDR phases
- [ ] Prompts include pacing/rhythm cues
- [ ] Skill labeling identifies EMDR-specific moves
- [ ] Fidelity validator checks for 8-phase structure

#### FR-007: Behavioral Metrics Collection
- **Collect** from each student response:
  - Response latency (time to respond)
  - Pause patterns (hesitation detection)
  - Reflection depth (complex vs. simple responses)
  - Question distribution (how many questions asked)
  - Acoustic features (if voice: pitch, pace, tone indicators)
  - Micro-skill sequence (order of skills used)
- **Store** in session object with timestamp

**Acceptance Criteria**:
- [ ] Metrics collected for every student utterance
- [ ] Stored in PostgreSQL with session ID
- [ ] Can be queried for analysis
- [ ] No personally identifying information

#### FR-008: Micro-Skill Taxonomy
- **Define** 30+ therapeutic micro-skills (across all approaches)
- **Examples**:
  - Empathic reflection
  - Open-ended question
  - Validating
  - Challenging/confronting
  - Reframing
  - Behavioral activation
  - Thought record
  - Grounding technique
  - Genogram exploration
  - Transference naming
  - etc.
- **Auto-tag** each AI response with skill labels

**Acceptance Criteria**:
- [ ] Taxonomy JSON file with 30+ skills
- [ ] Each skill has definition, approach(es), and prompt pattern
- [ ] Skill tagger returns list of skills per response

#### FR-009: Fidelity Validator
- **Check** each AI response for approach-specific rules:
  - BDT: At least one behavioral concept per 3 turns
  - Psychodynamic: Explores unconscious/patterns within 5 turns
  - Humanistic: Maintains empathic/non-judgmental tone
  - Systemic: References relationships/context every 4 turns
  - EMDR: Follows resource-building before trauma processing
- **Flag** responses that violate rules for manual review

**Acceptance Criteria**:
- [ ] Validator returns bool (pass/fail) + violations
- [ ] Can be called before sending response to student
- [ ] Logs violations for quality audit

#### FR-010: Crisis Detection
- **Detect** high-risk signals in student text:
  - Suicidal ideation ("I want to hurt myself", "no point")
  - Self-harm plans ("I'm going to...")
  - Severe distress without resources
  - Substance abuse escalation
  - Psychotic symptoms (hallucinations, delusions)
- **Action**: Escalate to human therapist immediately
- **Log** for safety audit trail

**Acceptance Criteria**:
- [ ] Crisis detector returns risk_level (low/medium/high)
- [ ] High → triggers session pause + human escalation
- [ ] All detections logged with timestamp
- [ ] Zero false negatives acceptable (even if false positives)

---

## 3. Technical Design

### File Structure
```
backend/app/kernels/
├── __init__.py              # Export all kernels
├── base.py                  # EkolKernel abstract base
├── bdt.py                   # BDT kernel implementation
├── psychodynamic.py         # Psychodynamic kernel
├── humanistic.py            # Humanistic kernel
├── systemic.py              # Systemic kernel
├── emdr.py                  # EMDR kernel
├── taxonomy.py              # Micro-skill definitions
├── metrics.py               # Behavioral metrics collection
├── validator.py             # Fidelity validator
├── crisis_detector.py       # Crisis detection logic
└── tests/
    ├── test_bdt_kernel.py
    ├── test_psychodynamic_kernel.py
    ├── test_humanistic_kernel.py
    ├── test_systemic_kernel.py
    ├── test_emdr_kernel.py
    ├── test_validator.py
    └── test_crisis_detector.py
```

### Core Classes

#### EkolKernel (Base)
```python
from abc import ABC, abstractmethod

class EkolKernel(ABC):
    """Abstract base for all Ekol kernels."""
    
    name: str  # "bdt", "psychodynamic", etc.
    
    @abstractmethod
    async def process(
        self,
        student_message: str,
        session_context: SessionContext,
        conversation_history: List[Message]
    ) -> KernelResponse:
        """
        Process student input and return AI response.
        
        Returns:
            KernelResponse(
                message: str,
                micro_skills: List[str],
                metrics: BehavioralMetrics,
                fidelity_check: FidelityResult,
                crisis_level: CrisisLevel
            )
        """
        pass
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return LLM system prompt for this kernel."""
        pass
    
    @abstractmethod
    def label_skills(self, response: str) -> List[str]:
        """Auto-tag micro-skills in response."""
        pass
    
    @abstractmethod
    def validate_fidelity(self, response: str) -> FidelityResult:
        """Check response adheres to this approach's rules."""
        pass
```

#### ResponseSchema
```python
from pydantic import BaseModel

class KernelResponse(BaseModel):
    message: str                           # AI therapist response
    micro_skills: List[str]                # Tagged skills
    metrics: BehavioralMetrics             # Collected metrics
    fidelity_check: FidelityResult         # Pass/fail + violations
    crisis_level: CrisisLevel              # low/medium/high
    next_decision_point: Optional[str]     # Next tree node
```

---

## 4. Implementation Tasks

### Phase 2A: Core Infrastructure
1. **Define EkolKernel base class** with all abstract methods
2. **Create micro-skill taxonomy** (JSON + Python)
3. **Build BehavioralMetrics** collection system
4. **Implement crisis detector** with pattern matching

### Phase 2B: Implement All 5 Kernels
1. **BDT Kernel**: behavior tree + behavioral activation logic
2. **Psychodynamic**: transference + defense mechanism logic
3. **Humanistic**: empathy + person-centered routing
4. **Systemic**: relational mapping + circular questioning
5. **EMDR**: phase-based structure + resource building

### Phase 2C: Validation & Testing
1. **Fidelity Validator**: approach-specific rule checking
2. **Unit tests**: each kernel with sample inputs
3. **Integration tests**: kernel + LLM + metrics together
4. **Crisis detector**: test with high-risk scenarios

### Phase 2D: Optimization
1. **LLM prompt engineering**: fine-tune for each kernel
2. **Decision tree optimization**: reduce latency
3. **Metrics aggregation**: efficient storage + querying

---

## 5. Success Criteria

### Code Quality
- [ ] >85% test coverage on kernels
- [ ] All type hints present (mypy --strict passing)
- [ ] Docstrings for all public methods
- [ ] Code follows Black/Flake8 standards

### Functional
- [ ] Each kernel processes 10+ test scenarios correctly
- [ ] Fidelity validator catches 95%+ of approach violations
- [ ] Crisis detector finds 100% of high-risk signals
- [ ] Micro-skill tagger achieves >80% accuracy

### Performance
- [ ] Kernel decision tree: <50ms per response
- [ ] LLM call: <2s (external API)
- [ ] Metrics collection: <10ms
- [ ] Crisis detection: <100ms

### Research-Ready
- [ ] All responses loggable with approach + skills
- [ ] Behavioral metrics queryable by session/student/approach
- [ ] Can generate learning curves (skill progression over time)

---

## 6. Dependencies

### External Libraries
- `openai` (GPT-4 Turbo for response generation)
- `pydantic` (data validation)
- `sqlalchemy` (storing metrics)
- `pytest` (testing)

### Internal Dependencies
- `backend/app/config.py` (LLM API keys)
- `backend/app/models/` (Session, Student models)
- `backend/app/database.py` (PostgreSQL connection)

### Data Dependencies
- Micro-skill taxonomy JSON
- Approach-specific prompt templates
- Crisis detection pattern file

---

## 7. Risk Mitigation

### Risk: LLM Responses Don't Match Approach
**Mitigation**: Fidelity validator + prompt engineering + human review in early versions

### Risk: False Positives on Crisis Detection
**Mitigation**: Conservative thresholds + manual review of flagged sessions

### Risk: Behavior Tree Too Rigid
**Mitigation**: Hybrid approach—tree provides skeleton, LLM adds flexibility within constraints

### Risk: Micro-skill Taxonomy Incomplete
**Mitigation**: Start with 30 common skills, expand based on real usage

---

## 8. Phase 2 Deliverables

By end of Phase 2:
- [ ] All 5 ekol kernels implemented
- [ ] 30+ micro-skill taxonomy
- [ ] Behavioral metrics collection
- [ ] Crisis detection system
- [ ] Fidelity validator
- [ ] >85% test coverage
- [ ] Ready for integration with SessionFSM (next spec)

---

## 9. Future Enhancements

- A/B testing different kernel configurations
- Machine learning to detect which approach works best for each student
- Multi-kernel sessions (switch approaches mid-session)
- Student feedback loop to improve kernel responses
- Integration with video-based observational learning

---

**Next Spec**: `/catalyze-spec "Session FSM with WebSocket support"`
