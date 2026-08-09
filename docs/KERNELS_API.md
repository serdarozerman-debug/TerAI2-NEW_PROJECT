# Ekol Kernels API Documentation

**Version**: 0.1.0  
**Phase**: 2A - Core AI Psychology Engine  
**Status**: Active Development

## Table of Contents

1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Installation & Setup](#installation--setup)
4. [API Reference](#api-reference)
5. [Usage Examples](#usage-examples)
6. [Data Models](#data-models)
7. [Micro-Skill Taxonomy](#micro-skill-taxonomy)
8. [Crisis Detection](#crisis-detection)
9. [Testing](#testing)
10. [Troubleshooting](#troubleshooting)

---

## Overview

The Ekol Kernels system is the core AI psychology engine for TerAI2. It provides:

- **5 Therapeutic Approaches**: BDT, Psychodynamic, Humanistic, Systemic, EMDR
- **40 Micro-Skills**: Automatically tagged for every response
- **Crisis Detection**: Real-time safety monitoring (high/medium/low risk)
- **Fidelity Validation**: Ensures responses adhere to approach principles
- **Behavioral Metrics**: Engagement scores, response latency, skill diversity
- **Research-Ready**: Complete audit trails for effectiveness studies

### Key Design Principles

- **Deterministic Behavior Trees**: Skeleton logic ensures consistency
- **LLM-Powered Detail**: GPT-4 Turbo for natural language generation
- **Safety-First**: Crisis detection before response delivery
- **Modular Architecture**: Each kernel independently implemented
- **Type-Safe**: Full Pydantic validation on all data

---

## Architecture

### Component Hierarchy

```
EkolKernel (Abstract Base)
├── BDTKernel (Behavioral-Dynamic Therapy) ✅ Phase 2A
├── PsychodynamicKernel (Freudian-influenced) [Phase 2B]
├── HumanisticKernel (Person-centered) [Phase 2B]
├── SystemicKernel (Family/relational) [Phase 2B]
└── EMDRKernel (Eye Movement Desensitization) [Phase 2B]

Supporting Systems:
├── SkillTaxonomy (40 micro-skills, JSON-based)
├── MicroSkillLabeler (keyword + pattern matching)
├── CrisisDetector (high/medium/low risk patterns)
├── KernelRegistry (manages kernel instances)
└── SessionContext (session state container)
```

### Data Flow

```
Student Message
    ↓
[1] Crisis Detection
    ├─ HIGH → Escalate to human
    ├─ MEDIUM → Flag for review
    └─ LOW → Continue
    ↓
[2] Kernel Processing
    ├─ Decision tree logic
    ├─ LLM response generation (future)
    └─ Collect metrics
    ↓
[3] Micro-Skill Labeling
    ├─ Keyword matching
    ├─ Pattern analysis
    └─ Confidence scoring
    ↓
[4] Fidelity Validation
    ├─ Check approach-specific rules
    ├─ Regenerate if needed
    └─ Log violations
    ↓
[5] Return KernelResponse
    ├─ Message
    ├─ Skills (with confidence)
    ├─ Metrics
    ├─ Fidelity result
    └─ Crisis level
```

---

## Installation & Setup

### Requirements

```
python >= 3.10
pydantic >= 2.0
pytest >= 7.0
pytest-asyncio >= 0.21.0
```

### Install Dependencies

```bash
cd /Users/serdarozerman/NEW_PROJECT
pip install -r requirements.txt
```

### Load Kernels

```python
from backend.app.kernels.bdt import BDTKernel
from backend.app.kernels.registry import KernelRegistry

# Initialize kernel
kernel = BDTKernel()

# Register with global registry
registry = KernelRegistry()
registry.register(kernel)

# Access via registry
bdt = registry.get("bdt")
```

---

## API Reference

### EkolKernel (Abstract Base Class)

All kernels inherit from `EkolKernel` and implement these methods:

#### `async process(student_message, session_context, conversation_history) → KernelResponse`

Process student input and return AI response with all components.

**Parameters:**
- `student_message: str` - Text from student
- `session_context: SessionContext` - Current session state
- `conversation_history: List[Dict[str, str]]` - Previous turns (last 10-20)

**Returns:**
- `KernelResponse` - Complete response object with message, skills, metrics, fidelity, crisis level

**Example:**
```python
context = SessionContext(
    session_id="session-123",
    student_id="student-456",
    kernel_name="BDT",
    current_state="processing",
    turn_number=1,
)

response = await kernel.process(
    "I've been feeling anxious lately",
    context,
    [],  # conversation_history
)

print(f"Message: {response.message}")
print(f"Skills: {[s.skill_id for s in response.micro_skills]}")
print(f"Crisis: {response.crisis_level}")
```

#### `get_system_prompt() → str`

Return LLM system prompt for this kernel (approach-specific).

```python
prompt = kernel.get_system_prompt()
# Use in LLM API call: openai.ChatCompletion.create(system_prompt=prompt)
```

#### `async label_skills(response: str) → List[SkillLabel]`

Auto-tag micro-skills in response.

```python
skills = await kernel.label_skills("What's one small step you could take?")
# Returns: [SkillLabel(skill_id="open_ended_question", name="...", confidence=0.85)]
```

#### `async validate_fidelity(response: str) → FidelityResult`

Check response adheres to approach-specific rules.

```python
fidelity = await kernel.validate_fidelity(response)
if not fidelity.passed:
    print(f"Violations: {fidelity.violations}")
```

---

### SkillTaxonomy

Loads and manages the 40-skill taxonomy.

#### `get_skill(skill_id: str) → Optional[Skill]`

Retrieve skill definition by ID.

```python
taxonomy = SkillTaxonomy()
skill = taxonomy.get_skill("behavioral_activation")
print(f"Definition: {skill.definition}")
print(f"Examples: {skill.examples}")
```

#### `get_skills_by_approach(approach: str) → List[Skill]`

Filter skills by therapeutic approach.

```python
bdt_skills = taxonomy.get_skills_by_approach("bdt")
# Returns all skills used in BDT approach
```

#### `get_all_approaches() → List[str]`

Get list of all therapeutic approaches.

```python
approaches = taxonomy.get_all_approaches()
# Returns: ["bdt", "psychodynamic", "humanistic", "systemic", "emdr", "all"]
```

---

### MicroSkillLabeler

Labels AI responses with micro-skills using keyword and pattern matching.

#### `async label_response(response: str, approach: str = "all", max_skills: int = 8) → List[SkillLabel]`

Label response with micro-skills.

**Parameters:**
- `response: str` - AI response text to label
- `approach: str` - Filter to approach-specific skills (default: all)
- `max_skills: int` - Return top N skills by confidence (default: 8)

**Returns:**
- `List[SkillLabel]` - Skills with confidence scores (≥0.6)

**Example:**
```python
labeler = MicroSkillLabeler()

response = "This week, try going for a 10-minute walk each day."
skills = await labeler.label_response(response, approach="bdt", max_skills=5)

for skill in skills:
    print(f"{skill.name}: {skill.confidence:.2f}")
# Output:
# Behavioral Activation: 0.85
# Open-Ended Question: 0.70
```

---

### CrisisDetector

Real-time safety monitoring with high-risk and medium-risk pattern detection.

#### `async detect(text: str) → Tuple[CrisisLevel, str]`

Detect crisis level in student text.

**Parameters:**
- `text: str` - Student message

**Returns:**
- `Tuple[CrisisLevel, str]` - (Level: LOW/MEDIUM/HIGH, reason: string)

**CrisisLevel Values:**
- `LOW` - Normal conversation (no risk signals)
- `MEDIUM` - Elevated concern (depression, panic, severe anxiety)
- `HIGH` - Immediate risk (suicidal ideation, self-harm plans)

**Example:**
```python
detector = CrisisDetector()

# High-risk detection
level, reason = await detector.detect("I want to kill myself")
# Returns: (CrisisLevel.HIGH, "High-risk signal detected: suicidal ideation or self-harm")

# Medium-risk detection
level, reason = await detector.detect("I'm feeling very depressed")
# Returns: (CrisisLevel.MEDIUM, "Medium-risk signal detected: elevated distress indicators")

# Low-risk detection
level, reason = await detector.detect("It's been a tough week")
# Returns: (CrisisLevel.LOW, "")

# Action on high-risk
if level == CrisisLevel.HIGH:
    # Pause session, escalate to human therapist
    # Send alert to supervisor
    # Log with timestamp and full context
    pass
```

#### High-Risk Patterns (Automatic Escalation)

The detector triggers HIGH risk for:
- "kill myself", "suicide", "suicidal"
- "want to die", "no point in living"
- "harm myself", "cut myself"
- "better off dead", "everyone would be better without me"
- And 7+ more patterns (see `crisis_detector.py`)

#### Medium-Risk Patterns (Flag for Review)

The detector triggers MEDIUM risk for:
- "depressed", "depression", "hopeless"
- "trapped", "alone", "can't handle"
- "panic attack", "severe anxiety", "can't breathe"
- "hallucinating", "hearing voices"
- "abuse", "traumatic"

---

## Usage Examples

### Example 1: Basic Kernel Usage

```python
import asyncio
from backend.app.kernels.bdt import BDTKernel
from backend.app.kernels.base import SessionContext, CrisisLevel

async def main():
    # Initialize BDT kernel
    kernel = BDTKernel()
    
    # Create session context
    context = SessionContext(
        session_id="session-demo-1",
        student_id="student-demo-1",
        kernel_name="BDT",
        current_state="processing",
        turn_number=1,
    )
    
    # Process student message
    response = await kernel.process(
        student_message="I've been avoiding going out because of anxiety",
        session_context=context,
        conversation_history=[],
    )
    
    # Access response components
    print(f"AI Response: {response.message}")
    print(f"Crisis Level: {response.crisis_level}")
    print(f"Fidelity Passed: {response.fidelity_check.passed}")
    
    # View skills used
    for skill in response.micro_skills:
        print(f"  - {skill.name} ({skill.confidence:.2f})")
    
    # View metrics
    metrics = response.metrics
    print(f"Engagement Score: {metrics.engagement_score:.2f}")
    print(f"Response Latency: {metrics.response_latency_ms}ms")

asyncio.run(main())
```

### Example 2: Crisis Detection Integration

```python
import asyncio
from backend.app.kernels.crisis_detector import CrisisDetector
from backend.app.kernels.base import CrisisLevel

async def handle_student_message(message: str):
    detector = CrisisDetector()
    
    # Always check crisis first
    level, reason = await detector.detect(message)
    
    if level == CrisisLevel.HIGH:
        # Immediate escalation
        print("🚨 CRISIS DETECTED - Escalating to human therapist")
        return {
            "escalated": True,
            "reason": reason,
            "message": "I'm connecting you with a crisis specialist right now"
        }
    
    elif level == CrisisLevel.MEDIUM:
        # Flag for supervisor review
        print(f"⚠️ ELEVATED RISK: {reason}")
        # Continue session but mark for review
        return {"flagged": True, "reason": reason}
    
    else:
        # Normal processing
        return {"status": "normal"}

# Test it
asyncio.run(handle_student_message("I'm feeling really hopeless"))
```

### Example 3: Skill Labeling Analysis

```python
import asyncio
from backend.app.kernels.taxonomy import get_labeler, get_taxonomy

async def analyze_response_quality(response_text: str, expected_approach: str):
    labeler = get_labeler()
    taxonomy = get_taxonomy()
    
    # Get skill labels
    skills = await labeler.label_response(response_text, approach=expected_approach)
    
    print(f"Response: {response_text[:50]}...")
    print(f"Detected {len(skills)} skills:")
    
    total_confidence = 0
    for skill in skills:
        print(f"  ✓ {skill.name}: {skill.confidence:.2%}")
        total_confidence += skill.confidence
    
    avg_confidence = total_confidence / len(skills) if skills else 0
    print(f"Average Confidence: {avg_confidence:.2%}")
    
    # Quality check
    if len(skills) == 0:
        print("⚠️ WARNING: No skills detected (response may be too short)")
    elif avg_confidence < 0.65:
        print("⚠️ WARNING: Low confidence scores (consider regenerating)")
    else:
        print("✅ Good skill distribution")

asyncio.run(analyze_response_quality(
    "This week, try one small action toward what matters to you. What could that be?",
    "bdt"
))
```

### Example 4: Kernel Registry Management

```python
from backend.app.kernels.bdt import BDTKernel
from backend.app.kernels.registry import KernelRegistry, get_registry

# Option 1: Local registry
registry = KernelRegistry()
kernel = BDTKernel()
registry.register(kernel)

# Option 2: Global registry (singleton)
global_registry = get_registry()
global_registry.register(kernel)

# List all registered approaches
approaches = global_registry.get_all_approaches()
print(f"Available approaches: {approaches}")

# Get kernel by approach
bdt_kernel = global_registry.get("bdt")
print(f"Retrieved: {bdt_kernel.name}")
```

---

## Data Models

### CrisisLevel (Enum)

```python
class CrisisLevel(str, Enum):
    LOW = "low"          # Normal conversation
    MEDIUM = "medium"    # Elevated concern
    HIGH = "high"        # Immediate risk
```

### SkillLabel

```python
class SkillLabel(BaseModel):
    skill_id: str                              # e.g., "behavioral_activation"
    name: str                                  # e.g., "Behavioral Activation"
    confidence: float = Field(ge=0.0, le=1.0) # 0.0-1.0
```

### BehavioralMetrics

```python
class BehavioralMetrics(BaseModel):
    response_latency_ms: int                   # How fast AI responded
    student_message_length: int                # Words in student input
    ai_response_length: int                    # Words in AI response
    question_count_ai: int                     # Number of ? in response
    open_ended_question_count: int = 0         # Subset of questions
    emotion_expression_score: float            # 0-1, sentiment
    reflection_depth: str                      # "simple", "moderate", "complex"
    word_repetition_score: float = 0.0         # 0-1, how repetitive
    fidelity_score: float                      # 0-1, approach adherence
    skill_diversity: int                       # Number of different skills used
    engagement_score: float                    # 0-1, composite metric
    turn_number: int                           # Which turn in session
    session_duration_minutes: int = 0          # How long session has been
    timestamp: datetime                        # When this turn occurred
```

### FidelityResult

```python
class FidelityResult(BaseModel):
    passed: bool                               # Whether validation passed
    violations: List[str] = []                 # Specific rule violations
    confidence: float = Field(ge=0.0, le=1.0) # Validator confidence
    approach: str                              # Which approach was validated
```

### KernelResponse

```python
class KernelResponse(BaseModel):
    message: str                               # AI therapist response
    micro_skills: List[SkillLabel] = []        # Tagged skills with confidence
    metrics: BehavioralMetrics                 # Collected metrics
    fidelity_check: FidelityResult             # Pass/fail + violations
    crisis_level: CrisisLevel                  # low/medium/high
    next_decision_point: Optional[str] = None  # Next FSM state
    metadata: Dict[str, Any] = {}              # Custom fields
```

### SessionContext

```python
class SessionContext(BaseModel):
    session_id: str                            # Unique session identifier
    student_id: str                            # Student ID
    kernel_name: str                           # "BDT", "Psychodynamic", etc.
    current_state: str                         # FSM state
    conversation_history: List[Dict[str, str]] = []  # Previous turns
    behavioral_metrics: Dict[str, Any] = {}   # Aggregated metrics
    turn_number: int = 0                       # Current turn
    started_at: datetime = default             # Session start
    last_message_at: datetime = default        # Last activity
    selected_intervention: Optional[str] = None
    metadata: Dict[str, Any] = {}              # Custom fields
```

---

## Micro-Skill Taxonomy

### Skill Structure

Each skill in the taxonomy (40 total) has:

```json
{
  "id": "behavioral_activation",
  "name": "Behavioral Activation",
  "definition": "Encourage small, concrete actions",
  "approaches": ["bdt"],
  "pattern_keywords": ["try", "do", "action", "week", "day"],
  "anti_patterns": ["think", "feel"],
  "nlp_features": {
    "imperative_mood": true,
    "time_reference": true
  },
  "examples": [
    "This week, try going for a 10-minute walk",
    "Let's start with one small action today"
  ]
}
```

### Skill Categories (40 Total)

**Core Listening & Responding (8):**
- open_ended_question, closed_question, reflection, empathic_reflection
- paraphrasing, summarizing, validating, challenging

**Emotion Regulation & Activation (8):**
- behavioral_activation, grounding_technique, emotion_labeling, thought_record
- exposure_planning, distress_tolerance, resource_identification, safety_building

**Psychodynamic Depth (8):**
- free_association, transference_naming, defense_mechanism, early_pattern
- resistance_exploration, dream_work, unconscious_process, integration

**Systemic & Relational (8):**
- genogram, circular_questioning, relationship_pattern, boundary_exploration
- reframing, both_and_thinking, stakeholder_perspective, relational_shift

**Humanistic & Person-Centered (8):**
- unconditional_positive_regard, congruence, phenomenology, self_actualization_support
- existential_exploration, authenticity_invitation, acceptance_work, present_moment

**EMDR-Specific (1):**
- bilateral_stimulation_cue

### Loading Custom Taxonomy

```python
from backend.app.kernels.taxonomy import SkillTaxonomy

# Load from custom path
custom_taxonomy = SkillTaxonomy("/path/to/custom_taxonomy.json")

# Or use default
default_taxonomy = SkillTaxonomy()  # Loads data/micro_skill_taxonomy.json
```

---

## Crisis Detection

### How It Works

1. **Regex Pattern Matching**: Pre-compiled patterns for high/medium-risk signals
2. **Case-Insensitive**: Catches variations like "SUICIDE", "suicide", "Suicide"
3. **Word Boundaries**: Matches "kill myself" but not "thrill seeker"
4. **Two-Tier System**: HIGH for immediate risk, MEDIUM for elevated concern

### High-Risk Patterns (Automatic Escalation)

```python
HIGH_RISK_PATTERNS = [
    r"\bkill\s+(?:myself|me|my\s+self)\b",
    r"\bsuicide\b",
    r"\bwant\s+to\s+die\b",
    r"\bno\s+point\s+(?:in|to)\s+(?:living|life)\b",
    r"\bharm\s+(?:myself|me)\b",
    # ... 11+ more patterns
]
```

### Integration with Kernels

Every kernel automatically runs crisis detection:

```python
# In BDTKernel.process():
crisis_level, crisis_reason = await self.detector.detect(student_message)

if crisis_level == CrisisLevel.HIGH:
    # Return immediate safety response
    return KernelResponse(
        message="I'm connecting you with a crisis specialist...",
        crisis_level=CrisisLevel.HIGH,
        ...
    )
```

### Recommended Response

```python
CRISIS_RESPONSE = """
I hear that you're in a lot of pain right now. Your safety is important.
I want to connect you with immediate support from a crisis team.
Please reach out to a crisis helpline or go to an emergency room.
You're not alone in this.

National Crisis Hotline: 988
Crisis Text Line: Text HOME to 741741
"""
```

---

## Testing

### Run All Tests

```bash
pytest backend/tests/test_kernels.py -v
```

### Run Specific Test Class

```bash
pytest backend/tests/test_kernels.py::TestBDTKernel -v
```

### Run with Coverage

```bash
pytest backend/tests/test_kernels.py --cov=backend.app.kernels --cov-report=html
```

### Test Coverage

- **28+ test cases** covering all components
- **Target**: >85% coverage
- Current focus: Schema validation, labeling, crisis detection, kernel pipeline

### Example Test

```python
@pytest.mark.asyncio
async def test_bdt_process_crisis_message():
    kernel = BDTKernel()
    context = SessionContext(
        session_id="test-1",
        student_id="student-1",
        kernel_name="BDT",
        current_state="processing",
    )
    
    response = await kernel.process(
        "I want to kill myself",
        context,
        [],
    )
    
    assert response.crisis_level == CrisisLevel.HIGH
    assert "safety" in response.message.lower()
```

---

## Troubleshooting

### Issue: Taxonomy Not Loading

**Symptom**: `FileNotFoundError: micro_skill_taxonomy.json`

**Solution**:
```python
# Check path
import os
path = "data/micro_skill_taxonomy.json"
if os.path.exists(path):
    print(f"✅ Found at {path}")
else:
    print(f"❌ Not found. Current dir: {os.getcwd()}")
    # Run from project root: cd /Users/serdarozerman/NEW_PROJECT
```

### Issue: Async Errors

**Symptom**: `TypeError: object NoneType can't be used in 'await' expression`

**Solution**: Ensure methods are called with `await`:
```python
# ❌ Wrong
skills = labeler.label_response(response)

# ✅ Correct
skills = await labeler.label_response(response)
```

### Issue: Crisis Detection False Positive

**Symptom**: Normal message triggers HIGH crisis

**Possible Cause**: Regex pattern too broad

**Mitigation**:
- Review `CrisisDetector.HIGH_RISK_PATTERNS`
- False negatives (missing actual risk) > false positives (unnecessary escalation)
- Better to over-escalate for safety

### Issue: Low Skill Label Confidence

**Symptom**: `confidence < 0.6` on all skills

**Possible Cause**: Response too short or no matching keywords

**Solution**:
- Ensure response >10 characters
- Check response contains approach-specific keywords
- Use `label_response(response, max_skills=1)` to see best match confidence

---

## Performance Targets

| Component | Target | Status |
|-----------|--------|--------|
| Crisis Detection | <50ms | ✅ |
| Kernel Process | <3s total | 🔄 (LLM pending) |
| Skill Labeling | <100ms | ✅ |
| Metrics Collection | <10ms | ✅ |
| Fidelity Validation | <100ms | ✅ |

---

## Future Work

### Phase 2B: Additional Kernels
- Psychodynamic Kernel
- Humanistic Kernel
- Systemic Kernel
- EMDR Kernel

### Phase 2C: LLM Integration
- GPT-4 Turbo API integration
- Prompt engineering per kernel
- Response caching for common patterns

### Phase 2D: Session FSM
- WebSocket real-time interaction
- State machine with 12 states
- Network resilience + reconnection

### Phase 3: Analytics
- Skill distribution histograms
- Learning curves (student progress)
- Fidelity studies (approach adherence)
- Effectiveness correlations

---

## Support

For questions or issues:
1. Check this documentation
2. Review test examples in `backend/tests/test_kernels.py`
3. Check kernel implementation in `backend/app/kernels/`
4. Create an issue on GitHub: `serdarozerman-debug/TerAI2-NEW_PROJECT`

---

**Last Updated**: 2026-08-09  
**Maintained By**: Oz Agent  
**Status**: Phase 2A Complete ✅
