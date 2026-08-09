# Specification: Micro-skill Labeling & Behavioral Metrics

**Status**: ACTIVE  
**Phase**: 2 - Ekol Kernels + Session FSM  
**Priority**: P0 (Critical path)  
**Created**: 2026-08-09  
**Version**: 0.1.0

---

## 1. Overview

Micro-skill labeling is the research-critical component that tags every AI therapist response with the therapeutic techniques used. Behavioral metrics quantify student engagement patterns. Together, they enable:
- **Learning analytics**: Track skill acquisition over time
- **Fidelity research**: Measure how well each kernel adheres to its approach
- **Effectiveness analysis**: Correlate skills with student outcomes
- **Curriculum design**: Optimize which skills to teach

This spec defines the micro-skill taxonomy (30+ techniques), the labeling algorithm, behavioral metrics collection, and the database schema for research queries.

---

## 2. Micro-Skill Taxonomy

### 2.1 Complete Skill List (40 Skills)

#### Core Listening & Responding (8 skills)

| Skill | Approach(es) | Definition | Example |
|-------|-------------|-----------|---------|
| **open_ended_question** | All | Question inviting elaboration, not yes/no | "What was that experience like for you?" |
| **closed_question** | All | Yes/no or specific fact question | "Did you sleep well?" |
| **reflection** | Humanistic, Psychodynamic | Mirror back student's emotions/content | Student: "I'm anxious" → AI: "Sounds like anxiety is weighing on you" |
| **empathic_reflection** | Humanistic | Mirror emotions with warmth | "That sounds really painful" |
| **paraphrasing** | All | Restate in slightly different words | Student: "I can't focus" → AI: "Concentration is challenging right now" |
| **summarizing** | All | Condense multiple points | "So far we've discussed X, Y, and Z" |
| **validating** | Humanistic | Affirm student's experience as understandable | "It makes sense you'd feel that way" |
| **challenging** | All | Gently confront inconsistency/avoidance | "I notice you haven't mentioned your family—tell me about that" |

#### Emotion Regulation & Activation (8 skills)

| Skill | Approach(es) | Definition | Example |
|-------|-------------|-----------|---------|
| **behavioral_activation** | BDT | Encourage small, concrete actions | "This week, try going for a 10-min walk" |
| **grounding_technique** | BDT, EMDR | Anchor to present moment (5 senses) | "Name 5 things you see right now" |
| **emotion_labeling** | BDT | Name specific emotion precisely | "That sounds like frustration, not anger" |
| **thought_record** | BDT | Identify thought → emotion → behavior chain | "What thought came before that feeling?" |
| **exposure_planning** | BDT | Design gradual approach to feared situation | "Let's make a ladder of steps to re-entering social situations" |
| **distress_tolerance** | BDT, EMDR | Teach crisis survival skills without changing emotion | "What can you do right now to get through this?" |
| **resource_identification** | EMDR, Humanistic | Discover internal/external strengths | "What helps you feel safe?" |
| **safety_building** | EMDR | Create sense of safety before processing | "Let's establish your safe place first" |

#### Psychodynamic Depth (8 skills)

| Skill | Approach(es) | Definition | Example |
|-------|-------------|-----------|---------|
| **free_association** | Psychodynamic | Invite unstructured exploration | "Say whatever comes to mind, no filter" |
| **transference_naming** | Psychodynamic | Point out student's projected feelings on therapist | "I notice you might be feeling toward me like you do toward your father" |
| **defense_mechanism** | Psychodynamic | Name unconscious protective strategy | "It sounds like you're minimizing how much that hurt" |
| **early_pattern** | Psychodynamic | Link current issue to childhood theme | "This reminds me of what you said about your relationship with your mother" |
| **resistance_exploration** | Psychodynamic | Investigate what the student avoids | "I notice you change the subject when we get close to this—what's scary?" |
| **dream_work** | Psychodynamic | Explore symbolic meanings in dreams | "What does the water represent to you?" |
| **unconscious_process** | Psychodynamic | Highlight non-conscious patterns | "Notice how you say you're fine, but your body language shows tension" |
| **integration** | Psychodynamic | Help reconcile contradictory parts of self | "Both can be true: you love them AND they hurt you" |

#### Systemic & Relational (8 skills)

| Skill | Approach(es) | Definition | Example |
|-------|-------------|-----------|---------|
| **genogram** | Systemic | Map family relationships/patterns | "Let's draw your family and see the patterns" |
| **circular_questioning** | Systemic | Ask how others perceive the student/situation | "How do you think your mom sees this?" |
| **relationship_pattern** | Systemic | Identify repeating interaction cycles | "In all your relationships, what's the pattern?" |
| **boundary_exploration** | Systemic | Examine where student ends, other begins | "What's your responsibility vs. their responsibility?" |
| **reframing** | Systemic | Offer alternative lens on relationship | "Instead of her rejecting you, what if she's protecting herself?" |
| **both_and_thinking** | Systemic | Hold complexity (not either/or) | "You can be angry at them AND understand their perspective" |
| **stakeholder_perspective** | Systemic | Explore what others need/want | "What do you think he needed from that situation?" |
| **relational_shift** | Systemic | Identify changes in how relationships work | "That's different than how you two usually relate" |

#### Humanistic & Person-Centered (8 skills)

| Skill | Approach(es) | Definition | Example |
|-------|-------------|-----------|---------|
| **unconditional_positive_regard** | Humanistic | Show acceptance without judgment | (Therapist's tone/attitude: "I'm here for you no matter what") |
| **congruence** | Humanistic | Be genuine, not clinical/distant | (Express real feelings appropriately, not mechanical) |
| **phenomenology** | Humanistic | Explore student's subjective inner world | "What does that experience feel like from your perspective?" |
| **self_actualization_support** | Humanistic | Help student move toward potential | "What would be the fuller version of you?" |
| **existential_exploration** | Humanistic | Question meaning, freedom, responsibility | "What does this mean about who you want to be?" |
| **authenticity_invitation** | Humanistic | Encourage honest expression | "What do you really want to say?" |
| **acceptance_work** | Humanistic | Build tolerance for what can't change | "What would it mean to accept this as part of your story?" |
| **present_moment** | Humanistic, EMDR | Focus on here-and-now experience | "What are you noticing right now?" |

#### EMDR-Specific (1 skill, integrated with others)

| Skill | Approach(es) | Definition | Example |
|-------|-------------|-----------|---------|
| **bilateral_stimulation_cue** | EMDR | Reference to rhythm/pacing as dual attention | "As you think about that, notice your breathing rhythm" |

---

## 2.2 Skill Taxonomy Data Structure

```json
{
  "skills": [
    {
      "id": "open_ended_question",
      "name": "Open-Ended Question",
      "definition": "Question inviting elaboration, not yes/no",
      "approaches": ["all"],
      "pattern_keywords": ["what", "how", "tell", "describe", "explain"],
      "anti_patterns": ["?", "didn't", "haven't"],
      "nlp_features": {
        "question_mark": true,
        "question_word": true,
        "wh_starter": true
      },
      "examples": [
        "What was that experience like for you?",
        "How did that make you feel?",
        "Tell me more about that"
      ]
    },
    {
      "id": "behavioral_activation",
      "name": "Behavioral Activation",
      "definition": "Encourage small, concrete actions",
      "approaches": ["bdt"],
      "pattern_keywords": ["try", "do", "action", "week", "day", "activity"],
      "anti_patterns": ["think", "feel", "understand"],
      "nlp_features": {
        "imperative_mood": true,
        "time_reference": true
      },
      "examples": [
        "This week, try going for a 10-minute walk",
        "Let's schedule a specific time for this"
      ]
    }
    // ... 38 more skills
  ],
  "metadata": {
    "total_skills": 40,
    "version": "0.1.0",
    "created_date": "2026-08-09"
  }
}
```

---

## 3. Micro-Skill Labeling Algorithm

### 3.1 Labeling Pipeline

```
AI Response Text
    ↓
[Tokenization + POS Tagging]
    ↓
[NLP Feature Extraction]
    ├── Question detection (open-ended vs closed)
    ├── Emotion words (empathy signals)
    ├── Action verbs (behavioral activation)
    ├── Reflection patterns
    ├── Relationship keywords (systemic)
    └── Existential language (humanistic)
    ↓
[Pattern Matching Against Taxonomy]
    ├── Keyword matching (high confidence if 2+ keywords)
    ├── Regex matching (anti-patterns to reduce false positives)
    └── Semantic similarity (embed response, compare to skill examples)
    ↓
[Confidence Scoring]
    ├── Pattern-based: 0.7-0.9
    ├── Keyword-based: 0.6-0.8
    └── Semantic-based: 0.5-0.85
    ↓
[Filtering & Aggregation]
    ├── Remove duplicates (e.g., reflection + empathic_reflection)
    ├── Keep only skills with confidence > threshold (0.6)
    ├── Rank by confidence
    └── Return top 5-8 skills per response
    ↓
[Output: List of Skills with Confidence Scores]
```

### 3.2 Implementation Details

#### Keyword Matching
```python
def keyword_match(response: str, skill: Skill) -> float:
    """Match response to skill via keywords."""
    keywords = skill.pattern_keywords
    anti_patterns = skill.anti_patterns
    
    # Count hits (case-insensitive, whole-word match)
    hits = sum(1 for kw in keywords if f"\\b{kw}\\b" in response.lower())
    
    # Penalize for anti-patterns
    misses = sum(1 for ap in anti_patterns if f"\\b{ap}\\b" in response.lower())
    
    # Confidence: (hits - misses) / len(keywords), clamped to [0, 1]
    confidence = max(0, (hits - misses) / max(len(keywords), 1))
    
    return min(confidence, 1.0)
```

#### NLP Feature Extraction
```python
def extract_nlp_features(response: str) -> Dict[str, bool]:
    """Extract linguistic features."""
    features = {}
    
    # Dependency parsing + POS tagging
    doc = nlp(response)  # spaCy
    
    # Question detection
    features["has_question"] = "?" in response
    features["has_wh_question"] = any(
        token.text.lower() in ["what", "how", "why", "who", "when", "where"]
        for token in doc
    )
    
    # Emotion words
    features["has_emotion_words"] = any(
        token.text.lower() in ["anxious", "sad", "angry", "frustrated", "happy"]
        for token in doc
    )
    
    # Action verbs
    features["has_action_verbs"] = any(
        token.pos_ == "VERB" and token.lemma_.lower() in ["try", "do", "go", "start", "attempt"]
        for token in doc
    )
    
    return features
```

#### Semantic Similarity
```python
def semantic_similarity(response: str, skill_examples: List[str]) -> float:
    """Compare response embedding to skill examples."""
    from sentence_transformers import SentenceTransformer
    
    model = SentenceTransformer("all-MiniLM-L6-v2")
    
    response_embed = model.encode(response)
    example_embeds = model.encode(skill_examples)
    
    # Max cosine similarity to any example
    similarities = [
        cosine_similarity([response_embed], [ex_embed])[0][0]
        for ex_embed in example_embeds
    ]
    
    return max(similarities) if similarities else 0.0
```

---

## 4. Behavioral Metrics

### 4.1 Metrics Collected Per Turn

| Metric | Definition | Unit | Collection Method |
|--------|-----------|------|------------------|
| **response_latency** | Time from student message send to AI response complete | milliseconds | Wall-clock time measurement |
| **student_message_length** | Number of words/characters in student input | words | Text tokenization |
| **ai_response_length** | Number of words/characters in AI response | words | Text tokenization |
| **word_frequency_student** | How often student uses repetitive words | count | Frequency analysis |
| **question_count_ai** | Number of questions in AI response | count | Regex pattern matching |
| **pause_detection** | Hesitation signals in student speech (if voice) | boolean | Audio processing (Phase 4) |
| **reflection_depth** | Complexity of student responses (simple/moderate/complex) | category | NLP analysis |
| **emotion_expression** | Emotion words or sentiment in student message | float | Sentiment analysis |
| **engagement_score** | How engaged student seems (active participation) | 0-1 | Aggregate of above metrics |
| **approach_fidelity_score** | How well response matches approach rules | 0-1 | Fidelity validator output |

### 4.2 Behavioral Metrics Schema

```python
from pydantic import BaseModel
from datetime import datetime

class BehavioralMetrics(BaseModel):
    """Metrics for one turn."""
    
    # Timing
    response_latency_ms: int           # How fast AI responded
    student_active_time_ms: int        # Time student spent typing
    
    # Message characteristics
    student_message_length: int        # Words in student input
    ai_response_length: int            # Words in AI response
    question_count_ai: int             # Number of ? in response
    open_ended_question_count: int     # Subset of questions
    
    # Student engagement
    emotion_expression_score: float    # 0-1, sentiment
    reflection_depth: str              # "simple", "moderate", "complex"
    word_repetition_score: float       # 0-1, how repetitive
    
    # Fidelity & quality
    fidelity_score: float              # 0-1, approach adherence
    skill_diversity: int               # Number of different skills used
    
    # Aggregate engagement
    engagement_score: float            # 0-1, composite metric
    
    # Context
    turn_number: int
    session_duration_minutes: int
    timestamp: datetime
```

### 4.3 Aggregated Session-Level Metrics

```python
class SessionMetricsSummary(BaseModel):
    """Aggregate metrics across entire session."""
    
    session_id: str
    student_id: str
    kernel_name: str
    
    # Averages
    avg_response_latency_ms: float
    avg_engagement_score: float
    avg_fidelity_score: float
    
    # Counts
    total_turns: int
    total_questions_asked: int
    total_skills_deployed: int
    skill_distribution: Dict[str, int]  # {skill_name: count}
    
    # Ranges
    min_engagement: float
    max_engagement: float
    
    # Duration
    session_duration_minutes: float
    student_active_time_minutes: float
    
    # Outcomes
    crisis_escalations: int
    fidelity_violations: int
```

---

## 5. Requirements

### Functional Requirements

#### FR-001: Micro-Skill Taxonomy
- **Maintain** JSON file with 40 therapeutic micro-skills
- **Include** for each skill: name, definition, approaches, keywords, examples, NLP patterns
- **Version** the taxonomy for research reproducibility
- **Support** additions/modifications without breaking code

**Acceptance Criteria**:
- [ ] Taxonomy JSON file validated against schema
- [ ] All 40 skills documented
- [ ] Accessible to labeling algorithm
- [ ] Versioned + git-tracked

#### FR-002: Skill Labeling Algorithm
- **Input**: AI response text (string)
- **Output**: List of skills with confidence scores
- **Method**: Multi-stage (keyword → NLP → semantic) with thresholding
- **Performance**: <100ms per response
- **Accuracy**: >80% match against human-labeled gold standard

**Acceptance Criteria**:
- [ ] Labels 40+ skill types
- [ ] Processes response <100ms
- [ ] Achieves >80% precision on test set
- [ ] Handles edge cases (empty response, only questions, etc.)

#### FR-003: Response-Level Metrics
- **Collect** 10 metrics per AI response (latency, length, questions, etc.)
- **Store** in PostgreSQL messages table
- **Enable** querying by metric ranges (e.g., "responses >2 seconds")
- **No blocking**: Metric collection doesn't delay response to student

**Acceptance Criteria**:
- [ ] All 10 metrics collected per response
- [ ] Stored within 1s of response send
- [ ] <10ms overhead on response latency
- [ ] Queryable in analytics queries

#### FR-004: Student Engagement Scoring
- **Compute** engagement score (0-1 scale) per turn:
  - Components: message length, emotion, reflection depth, question responsiveness
  - Weighted average: 40% emotion + 30% length + 20% depth + 10% responsiveness
- **Trend** engagement over session (detect fatigue/disengagement)
- **Use** to adjust AI responses (re-engage if dropping)

**Acceptance Criteria**:
- [ ] Engagement score computed per turn
- [ ] Ranges 0-1 with clear semantics
- [ ] Tracks trend over session
- [ ] Influences response generation (optional prompt adjustment)

#### FR-005: Session-Level Analytics
- **Aggregate** metrics across entire session
- **Compute**: Average latency, skill distribution, total engagement, duration
- **Store** in sessions table + analytics views
- **Enable** dashboard queries (e.g., "Show me all high-engagement sessions with BDT")

**Acceptance Criteria**:
- [ ] Session summary computed on session end
- [ ] Stored separately for fast queries
- [ ] Includes skill distribution histogram
- [ ] Queryable by kernel/approach/date range

#### FR-006: Skill Distribution Analysis
- **Track** which skills are used most per kernel
- **Compute** skill frequency (raw count + percentage)
- **Enable** fidelity research: "BDT kernel should use behavioral_activation in >40% of turns"
- **Report** deviations from expected distribution

**Acceptance Criteria**:
- [ ] Skill counts tracked per session
- [ ] Can query "all BDT sessions, skill distribution"
- [ ] Can set expected distribution targets
- [ ] Flags sessions where distribution deviates >20%

#### FR-007: Behavioral Anomaly Detection
- **Flag** unusual patterns:
  - Exceptionally long response latency (>5s)
  - Zero skills labeled (response too short/invalid)
  - Extremely low engagement (student disengaged)
  - Skill distribution far from expected (kernel malfunction?)
- **Log** anomalies for manual review
- **Don't block**: Continue session, but flag for post-session analysis

**Acceptance Criteria**:
- [ ] Detects 5+ anomaly types
- [ ] Logged with context for review
- [ ] No false alarms on edge cases
- [ ] Dashboard shows flagged sessions

#### FR-008: Learning Curve Analytics
- **Track** individual student progress over multiple sessions:
  - Response quality trend
  - Engagement trend
  - Skill incorporation (how well they integrate therapist skills)
- **Compute** learning metrics:
  - Week-over-week engagement change
  - Skill adoption rate
- **Use** for research: "Does BDT skill labeling correlate with student progress?"

**Acceptance Criteria**:
- [ ] Tracks metrics across sessions (need >1 session per student)
- [ ] Computes trend slopes (linear regression)
- [ ] Queryable by student/approach/time range
- [ ] Exportable for research analysis

---

## 6. Technical Design

### File Structure
```
backend/app/analytics/
├── __init__.py
├── taxonomy.py              # Skill taxonomy + JSON loader
├── labeler.py               # Micro-skill labeling algorithm
├── metrics.py               # Behavioral metrics collection
├── engagement.py            # Engagement scoring
├── anomaly_detector.py      # Detect unusual patterns
└── tests/
    ├── test_labeler.py
    ├── test_metrics.py
    ├── test_anomaly_detector.py
    └── fixtures/
        ├── test_responses.json
        └── gold_standard_labels.json

data/
└── micro_skill_taxonomy.json  # 40-skill taxonomy
```

### Core Classes

#### SkillTaxonomy
```python
from typing import List, Dict
from pydantic import BaseModel

class Skill(BaseModel):
    """Single micro-skill definition."""
    id: str
    name: str
    definition: str
    approaches: List[str]         # ["bdt", "humanistic", "all"]
    pattern_keywords: List[str]
    anti_patterns: List[str]
    examples: List[str]
    nlp_features: Dict[str, bool]

class SkillTaxonomy:
    """Load + query skill taxonomy."""
    
    def __init__(self, json_path: str):
        self.skills: Dict[str, Skill] = {}
        self._load_from_json(json_path)
    
    def get_skill(self, skill_id: str) -> Optional[Skill]:
        """Retrieve skill definition."""
        pass
    
    def get_skills_by_approach(self, approach: str) -> List[Skill]:
        """Filter skills by therapeutic approach."""
        pass
    
    def _load_from_json(self, path: str):
        """Load taxonomy from JSON file."""
        pass
```

#### MicroSkillLabeler
```python
from typing import List, Tuple

class SkillLabel(BaseModel):
    """Single skill label with confidence."""
    skill_id: str
    name: str
    confidence: float  # 0-1

class MicroSkillLabeler:
    """Label AI responses with micro-skills."""
    
    def __init__(self, taxonomy: SkillTaxonomy, nlp_model=None):
        self.taxonomy = taxonomy
        self.nlp = nlp_model or spacy.load("en_core_web_sm")
    
    async def label_response(
        self,
        response: str,
        approach: str,  # "bdt", "psychodynamic", etc.
        max_skills: int = 8
    ) -> List[SkillLabel]:
        """
        Label response with micro-skills.
        
        Returns: Top N skills by confidence (confidence > 0.6)
        """
        # Extract NLP features
        features = self._extract_features(response)
        
        # Score each skill
        scores = {}
        for skill in self.taxonomy.get_skills_by_approach(approach):
            confidence = self._score_skill(response, skill, features)
            if confidence > 0.6:
                scores[skill.id] = (skill.name, confidence)
        
        # Sort by confidence, return top N
        ranked = sorted(scores.items(), key=lambda x: x[1][1], reverse=True)
        
        return [
            SkillLabel(skill_id=s_id, name=name, confidence=conf)
            for s_id, (name, conf) in ranked[:max_skills]
        ]
    
    def _score_skill(
        self,
        response: str,
        skill: Skill,
        features: Dict
    ) -> float:
        """Score single skill via multiple methods."""
        keyword_score = self._keyword_match(response, skill)
        feature_score = self._feature_match(features, skill)
        semantic_score = self._semantic_match(response, skill)
        
        # Weighted average
        return 0.5 * keyword_score + 0.3 * feature_score + 0.2 * semantic_score
    
    def _extract_features(self, response: str) -> Dict[str, bool]:
        """Extract NLP features from response."""
        pass
    
    def _keyword_match(self, response: str, skill: Skill) -> float:
        """Keyword-based scoring."""
        pass
    
    def _feature_match(self, features: Dict, skill: Skill) -> float:
        """Feature-based scoring."""
        pass
    
    def _semantic_match(self, response: str, skill: Skill) -> float:
        """Semantic similarity scoring."""
        pass
```

#### MetricsCollector
```python
class MetricsCollector:
    """Collect behavioral metrics per turn."""
    
    async def collect_metrics(
        self,
        student_message: str,
        ai_response: str,
        response_latency_ms: int,
        fidelity_score: float,
        labeled_skills: List[SkillLabel],
        turn_number: int
    ) -> BehavioralMetrics:
        """Compute all metrics for this turn."""
        
        student_words = len(student_message.split())
        ai_words = len(ai_response.split())
        question_count = ai_response.count("?")
        
        # Sentiment
        sentiment = self._analyze_sentiment(student_message)
        emotion_score = sentiment.positive
        
        # Reflection depth
        depth = self._analyze_depth(student_message)
        
        # Engagement (weighted combination)
        engagement = 0.4 * emotion_score + 0.3 * min(student_words / 50, 1.0) \
                     + 0.2 * self._depth_score(depth) + 0.1 * min(question_count / 5, 1.0)
        
        return BehavioralMetrics(
            response_latency_ms=response_latency_ms,
            student_message_length=student_words,
            ai_response_length=ai_words,
            question_count_ai=question_count,
            emotion_expression_score=emotion_score,
            reflection_depth=depth,
            fidelity_score=fidelity_score,
            skill_diversity=len(labeled_skills),
            engagement_score=engagement,
            turn_number=turn_number,
            timestamp=datetime.utcnow()
        )
    
    def _analyze_sentiment(self, text: str):
        """Return sentiment (pos/neg/neutral)."""
        pass
    
    def _analyze_depth(self, text: str) -> str:
        """Categorize reflection depth."""
        pass
```

---

## 7. Database Schema

### Analytics Tables

```sql
-- Extends existing messages table with skill labels
CREATE TABLE message_skills (
    id UUID PRIMARY KEY,
    message_id UUID NOT NULL REFERENCES messages(id),
    skill_id VARCHAR(50) NOT NULL,
    skill_name VARCHAR(100) NOT NULL,
    confidence FLOAT NOT NULL CHECK (confidence >= 0 AND confidence <= 1),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX (message_id),
    INDEX (skill_id)
);

-- Session-level analytics
CREATE TABLE session_analytics (
    id UUID PRIMARY KEY,
    session_id UUID NOT NULL UNIQUE REFERENCES sessions(id),
    avg_response_latency_ms FLOAT,
    avg_engagement_score FLOAT,
    avg_fidelity_score FLOAT,
    total_turns INT,
    total_questions_asked INT,
    total_skills_deployed INT,
    skill_distribution JSONB,  -- {skill_id: count, ...}
    min_engagement FLOAT,
    max_engagement FLOAT,
    session_duration_minutes FLOAT,
    student_active_time_minutes FLOAT,
    crisis_escalations INT,
    fidelity_violations INT,
    computed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX (session_id),
    INDEX (computed_at)
);

-- Flagged sessions (anomalies)
CREATE TABLE flagged_sessions (
    id UUID PRIMARY KEY,
    session_id UUID NOT NULL REFERENCES sessions(id),
    flag_type VARCHAR(100),  -- "high_latency", "low_engagement", etc.
    description TEXT,
    metric_value FLOAT,
    threshold FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX (session_id),
    INDEX (flag_type)
);
```

---

## 8. Implementation Plan

### Phase 2A: Skill Taxonomy & Labeler
1. Create micro_skill_taxonomy.json (40 skills)
2. Implement SkillTaxonomy loader + validation
3. Build MicroSkillLabeler with keyword + feature matching
4. Integrate sentence-transformers for semantic matching
5. Achieve >80% accuracy on test set

### Phase 2B: Metrics Collection
1. Implement MetricsCollector
2. Integrate into SessionFSM.process_message()
3. Add engagement scoring algorithm
4. Store metrics in messages + analytics tables
5. Build query layer for metrics

### Phase 2C: Analytics & Aggregation
1. Implement session-level aggregation
2. Build skill distribution histograms
3. Create anomaly detection logic
4. Auto-flag unusual sessions
5. Add dashboard query endpoints

### Phase 2D: Testing & Validation
1. Unit tests for labeler (>85% coverage)
2. Gold-standard labeling task (manual labels)
3. Integration tests (end-to-end labeling)
4. Performance tests (<100ms per response)
5. Load testing (1000+ concurrent sessions)

---

## 9. Success Criteria

### Code Quality
- [ ] >85% test coverage on analytics module
- [ ] All type hints present (mypy --strict passing)
- [ ] Docstrings complete
- [ ] Code follows Black/Flake8

### Functional
- [ ] All 40 skills labeled correctly
- [ ] Labeler achieves >80% accuracy vs. human labels
- [ ] Metrics collected for 100% of responses
- [ ] Engagement score correlates with fidelity (research validation)

### Performance
- [ ] Labeling: <100ms per response
- [ ] Metrics collection: <10ms
- [ ] Session aggregation: <500ms
- [ ] Dashboard queries: <2s for typical range

### Research-Ready
- [ ] Can generate learning curves
- [ ] Can compare skill distribution across kernels
- [ ] Can track skill adoption per student
- [ ] Anomaly reports match manual review

---

## 10. Research Applications

With this system, researchers can:

1. **Fidelity Studies**
   - "Do BDT responses use behavioral_activation as intended?"
   - Query: skill_distribution for kernel="bdt", expect >40% behavioral_activation

2. **Effectiveness Analysis**
   - "Which skills correlate with positive student outcomes?"
   - Correlate skill_distribution with pre/post assessment scores

3. **Learning Curves**
   - "Do students improve engagement over time?"
   - Track engagement_score trend per student

4. **Comparative Effectiveness**
   - "Does BDT outperform Humanistic for anxiety?"
   - Compare average_engagement/fidelity by kernel

5. **Micro-skill Development**
   - "When do students first show open_ended_questions?"
   - Track turn-by-turn skill incorporation

---

## 11. Dependencies

### External Libraries
- `spacy` (NLP + POS tagging)
- `sentence-transformers` (semantic embeddings)
- `textblob` (sentiment analysis, optional)
- `numpy` (numerical computations)

### Internal
- `app.kernels.taxonomy` (skill definitions)
- `app.models` (Message, Session models)
- `app.database` (PostgreSQL + Redis)

---

## 12. Phase 2 Deliverables

By end of Phase 2:
- [ ] Micro-skill taxonomy (40 skills) finalized
- [ ] Labeling algorithm >80% accurate
- [ ] Metrics collection for all response types
- [ ] Session analytics aggregation
- [ ] Anomaly detection working
- [ ] Dashboard-ready data model
- [ ] >85% test coverage
- [ ] Ready for research analysis (Phase 3)

---

**Next Step**: After all three Phase 2 specs complete (Ekol Kernels, Session FSM, Micro-skill Labeling), execute `/forge-spec` to begin TDD-based implementation.
