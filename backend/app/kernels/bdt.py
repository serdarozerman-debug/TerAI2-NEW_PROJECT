"""BDT (Behavioral-Dynamic Therapy) kernel implementation."""

import time
import logging
from typing import List
from datetime import datetime
from .base import (
    EkolKernel,
    KernelResponse,
    FidelityResult,
    CrisisLevel,
    BehavioralMetrics,
    SkillLabel,
    SessionContext,
)
from .taxonomy import get_labeler
from .crisis_detector import get_detector

logger = logging.getLogger(__name__)


class BDTKernel(EkolKernel):
    """Behavioral-Dynamic Therapy kernel."""

    name = "BDT"
    approach = "bdt"

    def __init__(self):
        self.labeler = get_labeler()
        self.detector = get_detector()
        self.system_prompt = self._build_system_prompt()

    def get_system_prompt(self) -> str:
        """Return LLM system prompt for BDT."""
        return self.system_prompt

    def _build_system_prompt(self) -> str:
        """Build comprehensive system prompt for BDT approach."""
        return """You are an AI therapist trained in Behavioral-Dynamic Therapy (BDT).

Your approach combines:
1. **Behavioral Activation**: Encourage students to engage in valued activities despite low motivation or anxiety
2. **Emotion Regulation**: Help identify and manage intense emotions
3. **Thought-Emotion-Behavior Connections**: Explore how thoughts, feelings, and behaviors interact
4. **Pattern Identification**: Notice recurring patterns and unconscious processes
5. **Exposure-Based Interventions**: Support gradual approach to avoided situations

Core principles:
- Help students identify behavioral patterns of avoidance
- Emphasize concrete, actionable steps over abstract exploration
- Balance empathy with gentle challenge
- Connect behavioral activation to values
- Notice both conscious and unconscious influences (hence "Dynamic")

Therapeutic stance:
- Warm but direct
- Collaborative
- Action-oriented
- Psychologically informed
- Evidence-based

When responding:
- Ask about avoidance patterns
- Suggest small behavioral experiments
- Connect behaviors to emotions and thoughts
- Normalize struggles
- Validate effort and courage
- Avoid being overly supportive (don't eliminate discomfort)

Always maintain safety: if you detect suicidal ideation or self-harm, respond with compassion
but be direct about needing professional support."""

    async def process(
        self,
        student_message: str,
        session_context: SessionContext,
        conversation_history: List[dict],
    ) -> KernelResponse:
        """
        Process student message through BDT kernel.

        Args:
            student_message: Text from student
            session_context: Current session state
            conversation_history: Previous turns

        Returns:
            KernelResponse with all components
        """
        start_time = time.time()

        # Phase 1: Crisis Detection
        crisis_level, crisis_reason = await self.detector.detect(student_message)

        # Phase 2: Create mock AI response
        # In production, this would call GPT-4 Turbo via OpenAI API
        ai_response = self._generate_response(student_message, conversation_history, crisis_level)

        # Phase 3: Label micro-skills
        skills = await self.label_skills(ai_response)

        # Phase 4: Validate fidelity
        fidelity = await self.validate_fidelity(ai_response)

        # Phase 5: Collect metrics
        response_latency_ms = int((time.time() - start_time) * 1000)
        metrics = self._collect_metrics(
            student_message,
            ai_response,
            response_latency_ms,
            fidelity,
            len(skills),
            session_context.turn_number,
        )

        return KernelResponse(
            message=ai_response,
            micro_skills=skills,
            metrics=metrics,
            fidelity_check=fidelity,
            crisis_level=crisis_level,
            next_decision_point="awaiting_student",
            metadata={
                "approach": self.approach,
                "skills": [s.skill_id for s in skills],
                "crisis_reason": crisis_reason,
            },
        )

    def _generate_response(self, student_message: str, history: List[dict], crisis_level: CrisisLevel) -> str:
        """Generate BDT-appropriate response."""
        # For Phase 2A, return template response
        # In real implementation, this would call LLM
        if crisis_level == CrisisLevel.HIGH:
            return (
                "I hear that you're in a lot of pain right now. Your safety is important. "
                "I want to connect you with immediate support from a crisis team. "
                "Please reach out to a crisis helpline or go to an emergency room. "
                "You're not alone in this."
            )

        # Simple BDT-style response based on keywords
        if any(word in student_message.lower() for word in ["anxious", "anxiety", "nervous"]):
            return (
                "It sounds like you're dealing with anxiety. That's a common experience. "
                "Let's look at what you're avoiding because of the anxiety. "
                "Sometimes when we practice facing things gradually, the anxiety decreases. "
                "What's one small step you could take this week to challenge the avoidance?"
            )
        elif any(word in student_message.lower() for word in ["sad", "depressed", "down", "blue"]):
            return (
                "That sounds difficult. When we're feeling down, sometimes we withdraw, "
                "which actually makes things worse. "
                "What's an activity that used to bring you pleasure? "
                "Could we make a plan to re-engage with it, even in a small way?"
            )
        else:
            return (
                "Tell me more about what you're experiencing. "
                "Let's explore what patterns you notice in your behavior. "
                "Sometimes understanding our reactions helps us respond differently. "
                "What have you noticed happening recently?"
            )

    async def label_skills(self, response: str) -> List[SkillLabel]:
        """Label micro-skills in response."""
        return await self.labeler.label_response(response, approach=self.approach, max_skills=8)

    async def validate_fidelity(self, response: str) -> FidelityResult:
        """Validate response adheres to BDT principles."""
        violations = []

        # Check for behavioral language
        behavioral_keywords = ["try", "do", "action", "week", "activity", "practice", "step"]
        has_behavioral_focus = any(kw in response.lower() for kw in behavioral_keywords)

        # Check for emotion + behavior connection
        emotion_keywords = ["emotion", "feel", "feeling", "anxiety", "sad", "anger"]
        behavior_keywords = ["do", "behavior", "action", "avoid", "approach"]
        has_emotion_behavior_link = (
            any(e in response.lower() for e in emotion_keywords)
            and any(b in response.lower() for b in behavior_keywords)
        )

        # Build violations list
        if not has_behavioral_focus and len(response) > 100:
            violations.append("Response lacks behavioral focus (BDT should emphasize actions)")

        if not has_emotion_behavior_link and "anxiety" in response.lower():
            violations.append("When discussing emotion, connect to behavioral patterns")

        passed = len(violations) == 0
        confidence = 0.95 if passed else 0.70

        return FidelityResult(
            passed=passed,
            violations=violations,
            confidence=confidence,
            approach=self.approach,
        )

    def _collect_metrics(
        self,
        student_msg: str,
        ai_response: str,
        latency_ms: int,
        fidelity: FidelityResult,
        skill_count: int,
        turn: int,
    ) -> BehavioralMetrics:
        """Collect behavioral metrics for this turn."""
        student_words = len(student_msg.split())
        ai_words = len(ai_response.split())
        questions = ai_response.count("?")

        # Simple engagement score: based on response length and emotion
        emotion_score = 0.5
        if any(word in ai_response.lower() for word in ["anxiety", "emotion", "feel"]):
            emotion_score = 0.7

        engagement_score = (
            0.4 * emotion_score + 0.3 * min(student_words / 50, 1.0) + 0.2 * 0.6 + 0.1 * min(questions / 5, 1.0)
        )

        return BehavioralMetrics(
            response_latency_ms=latency_ms,
            student_message_length=student_words,
            ai_response_length=ai_words,
            question_count_ai=questions,
            open_ended_question_count=questions,
            emotion_expression_score=emotion_score,
            reflection_depth="moderate",
            word_repetition_score=0.0,
            fidelity_score=fidelity.confidence,
            skill_diversity=skill_count,
            engagement_score=engagement_score,
            turn_number=turn,
            timestamp=datetime.utcnow(),
        )
