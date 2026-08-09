"""Base EkolKernel abstract class and response schemas."""

from abc import ABC, abstractmethod
from enum import Enum
from typing import List, Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class CrisisLevel(str, Enum):
    """Crisis risk levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class FidelityResult(BaseModel):
    """Fidelity validation result."""
    passed: bool
    violations: List[str] = Field(default_factory=list)
    confidence: float = Field(ge=0.0, le=1.0)
    approach: str


class BehavioralMetrics(BaseModel):
    """Metrics collected per turn."""
    response_latency_ms: int
    student_message_length: int
    ai_response_length: int
    question_count_ai: int
    open_ended_question_count: int = 0
    emotion_expression_score: float = Field(ge=0.0, le=1.0, default=0.5)
    reflection_depth: str = "moderate"  # simple, moderate, complex
    word_repetition_score: float = Field(ge=0.0, le=1.0, default=0.0)
    fidelity_score: float = Field(ge=0.0, le=1.0)
    skill_diversity: int = 0
    engagement_score: float = Field(ge=0.0, le=1.0)
    turn_number: int
    session_duration_minutes: int = 0
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class SkillLabel(BaseModel):
    """Skill label with confidence score."""
    skill_id: str
    name: str
    confidence: float = Field(ge=0.0, le=1.0)


class KernelResponse(BaseModel):
    """Response from ekol kernel execution."""
    message: str
    micro_skills: List[SkillLabel] = Field(default_factory=list)
    metrics: BehavioralMetrics
    fidelity_check: FidelityResult
    crisis_level: CrisisLevel
    next_decision_point: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)


class SessionContext(BaseModel):
    """Session state container."""
    session_id: str
    student_id: str
    kernel_name: str
    current_state: str
    conversation_history: List[Dict[str, str]] = Field(default_factory=list)
    behavioral_metrics: Dict[str, Any] = Field(default_factory=dict)
    turn_number: int = 0
    started_at: datetime = Field(default_factory=datetime.utcnow)
    last_message_at: datetime = Field(default_factory=datetime.utcnow)
    selected_intervention: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)


class EkolKernel(ABC):
    """Abstract base class for all therapeutic kernels."""

    name: str
    approach: str  # "bdt", "psychodynamic", "humanistic", "systemic", "emdr"

    @abstractmethod
    async def process(
        self,
        student_message: str,
        session_context: SessionContext,
        conversation_history: List[Dict[str, str]],
    ) -> KernelResponse:
        """
        Process student input and return AI response.

        Args:
            student_message: Text from student
            session_context: Current session state
            conversation_history: Previous turns (last 10-20)

        Returns:
            KernelResponse with message, skills, metrics, fidelity, crisis level
        """
        pass

    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return LLM system prompt for this kernel."""
        pass

    @abstractmethod
    async def label_skills(self, response: str) -> List[SkillLabel]:
        """Auto-tag micro-skills in response."""
        pass

    @abstractmethod
    async def validate_fidelity(self, response: str) -> FidelityResult:
        """Check response adheres to this approach's rules."""
        pass

    def get_metadata(self) -> Dict[str, Any]:
        """Return kernel metadata."""
        return {
            "name": self.name,
            "approach": self.approach,
        }
