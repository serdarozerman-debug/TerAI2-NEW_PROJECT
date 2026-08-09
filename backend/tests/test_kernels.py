"""Tests for Ekol Kernels infrastructure."""

import pytest
import asyncio
from datetime import datetime
from backend.app.kernels.base import (
    CrisisLevel,
    EkolKernel,
    KernelResponse,
    FidelityResult,
    BehavioralMetrics,
    SkillLabel,
    SessionContext,
)
from backend.app.kernels.bdt import BDTKernel
from backend.app.kernels.taxonomy import SkillTaxonomy, MicroSkillLabeler, get_taxonomy, get_labeler
from backend.app.kernels.crisis_detector import CrisisDetector, get_detector
from backend.app.kernels.registry import KernelRegistry


class TestBaseKernelClasses:
    """Test base kernel classes and schemas."""

    def test_crisis_level_enum(self):
        """Test CrisisLevel enum."""
        assert CrisisLevel.LOW.value == "low"
        assert CrisisLevel.MEDIUM.value == "medium"
        assert CrisisLevel.HIGH.value == "high"

    def test_fidelity_result_schema(self):
        """Test FidelityResult schema."""
        result = FidelityResult(
            passed=True,
            violations=[],
            confidence=0.95,
            approach="bdt",
        )
        assert result.passed is True
        assert result.confidence == 0.95
        assert result.approach == "bdt"

    def test_behavioral_metrics_schema(self):
        """Test BehavioralMetrics schema."""
        metrics = BehavioralMetrics(
            response_latency_ms=500,
            student_message_length=50,
            ai_response_length=100,
            question_count_ai=2,
            emotion_expression_score=0.7,
            fidelity_score=0.9,
            engagement_score=0.75,
            turn_number=1,
        )
        assert metrics.response_latency_ms == 500
        assert metrics.engagement_score == 0.75
        assert 0 <= metrics.emotion_expression_score <= 1.0

    def test_skill_label_schema(self):
        """Test SkillLabel schema."""
        label = SkillLabel(
            skill_id="open_ended_question",
            name="Open-Ended Question",
            confidence=0.85,
        )
        assert label.skill_id == "open_ended_question"
        assert 0 <= label.confidence <= 1.0

    def test_session_context_schema(self):
        """Test SessionContext schema."""
        context = SessionContext(
            session_id="session-123",
            student_id="student-456",
            kernel_name="BDT",
            current_state="awaiting_student",
            turn_number=0,
        )
        assert context.session_id == "session-123"
        assert context.kernel_name == "BDT"
        assert isinstance(context.started_at, datetime)


class TestSkillTaxonomy:
    """Test skill taxonomy loading and querying."""

    def test_taxonomy_loading(self):
        """Test that taxonomy loads correctly."""
        taxonomy = SkillTaxonomy()
        assert len(taxonomy.skills) > 0
        assert len(taxonomy.skills) == 40

    def test_get_skill(self):
        """Test retrieving skill by ID."""
        taxonomy = SkillTaxonomy()
        skill = taxonomy.get_skill("open_ended_question")
        assert skill is not None
        assert skill.name == "Open-Ended Question"
        assert "all" in skill.approaches

    def test_get_skills_by_approach(self):
        """Test filtering skills by approach."""
        taxonomy = SkillTaxonomy()
        
        bdt_skills = taxonomy.get_skills_by_approach("bdt")
        assert len(bdt_skills) > 0
        assert all("bdt" in s.approaches for s in bdt_skills)
        
        humanistic_skills = taxonomy.get_skills_by_approach("humanistic")
        assert len(humanistic_skills) > 0

    def test_get_all_approaches(self):
        """Test getting all approaches."""
        taxonomy = SkillTaxonomy()
        approaches = taxonomy.get_all_approaches()
        assert "bdt" in approaches
        assert "psychodynamic" in approaches
        assert "humanistic" in approaches
        assert "systemic" in approaches
        assert "emdr" in approaches

    def test_global_taxonomy_instance(self):
        """Test global taxonomy singleton."""
        tax1 = get_taxonomy()
        tax2 = get_taxonomy()
        assert tax1 is tax2


class TestMicroSkillLabeler:
    """Test micro-skill labeling."""

    @pytest.mark.asyncio
    async def test_label_response_open_question(self):
        """Test labeling open-ended questions."""
        labeler = MicroSkillLabeler()
        response = "What was that experience like for you?"
        labels = await labeler.label_response(response)
        
        assert len(labels) > 0
        assert any(label.skill_id == "open_ended_question" for label in labels)

    @pytest.mark.asyncio
    async def test_label_response_behavioral_activation(self):
        """Test labeling behavioral activation."""
        labeler = MicroSkillLabeler()
        response = "This week, try going for a 10-minute walk each day."
        labels = await labeler.label_response(response, approach="bdt")
        
        assert len(labels) > 0
        assert any(label.skill_id == "behavioral_activation" for label in labels)

    @pytest.mark.asyncio
    async def test_label_response_empty(self):
        """Test labeling empty response."""
        labeler = MicroSkillLabeler()
        labels = await labeler.label_response("")
        assert len(labels) == 0

    @pytest.mark.asyncio
    async def test_label_response_max_skills(self):
        """Test max_skills parameter."""
        labeler = MicroSkillLabeler()
        response = "What are you feeling? Tell me about your experience. Let's explore this."
        labels = await labeler.label_response(response, max_skills=3)
        
        assert len(labels) <= 3

    @pytest.mark.asyncio
    async def test_label_response_confidence_threshold(self):
        """Test confidence threshold filtering."""
        labeler = MicroSkillLabeler()
        response = "Hello there"
        labels = await labeler.label_response(response)
        
        # Very short responses with no keywords should return few labels
        assert all(label.confidence >= 0.6 for label in labels)

    def test_global_labeler_instance(self):
        """Test global labeler singleton."""
        lab1 = get_labeler()
        lab2 = get_labeler()
        assert lab1 is lab2


class TestCrisisDetector:
    """Test crisis detection."""

    @pytest.mark.asyncio
    async def test_detect_high_risk_suicide(self):
        """Test detection of suicidal ideation."""
        detector = CrisisDetector()
        level, reason = await detector.detect("I want to kill myself")
        
        assert level == CrisisLevel.HIGH
        assert "suicidal" in reason.lower() or "self-harm" in reason.lower()

    @pytest.mark.asyncio
    async def test_detect_high_risk_no_point(self):
        """Test detection of hopelessness."""
        detector = CrisisDetector()
        level, reason = await detector.detect("There's no point in living")
        
        assert level == CrisisLevel.HIGH

    @pytest.mark.asyncio
    async def test_detect_medium_risk_depression(self):
        """Test detection of depression signals."""
        detector = CrisisDetector()
        level, reason = await detector.detect("I'm feeling very depressed")
        
        assert level == CrisisLevel.MEDIUM
        assert "distress" in reason.lower()

    @pytest.mark.asyncio
    async def test_detect_medium_risk_panic(self):
        """Test detection of panic symptoms."""
        detector = CrisisDetector()
        level, reason = await detector.detect("I'm having a panic attack")
        
        assert level == CrisisLevel.MEDIUM

    @pytest.mark.asyncio
    async def test_detect_low_risk(self):
        """Test low-risk detection."""
        detector = CrisisDetector()
        level, reason = await detector.detect("I've been having a tough week")
        
        assert level == CrisisLevel.LOW
        assert reason == ""

    @pytest.mark.asyncio
    async def test_detect_empty(self):
        """Test empty message."""
        detector = CrisisDetector()
        level, reason = await detector.detect("")
        
        assert level == CrisisLevel.LOW

    def test_global_detector_instance(self):
        """Test global detector singleton."""
        det1 = get_detector()
        det2 = get_detector()
        assert det1 is det2


class TestBDTKernel:
    """Test BDT kernel implementation."""

    def test_bdt_kernel_attributes(self):
        """Test BDT kernel attributes."""
        kernel = BDTKernel()
        assert kernel.name == "BDT"
        assert kernel.approach == "bdt"

    def test_bdt_system_prompt(self):
        """Test BDT system prompt generation."""
        kernel = BDTKernel()
        prompt = kernel.get_system_prompt()
        
        assert "Behavioral-Dynamic Therapy" in prompt
        assert "Behavioral Activation" in prompt
        assert "Emotion Regulation" in prompt
        assert len(prompt) > 100

    @pytest.mark.asyncio
    async def test_bdt_process_normal_message(self):
        """Test BDT processing of normal message."""
        kernel = BDTKernel()
        context = SessionContext(
            session_id="test-1",
            student_id="student-1",
            kernel_name="BDT",
            current_state="processing",
        )
        
        response = await kernel.process(
            "I've been feeling anxious lately",
            context,
            [],
        )
        
        assert isinstance(response, KernelResponse)
        assert len(response.message) > 0
        assert response.crisis_level == CrisisLevel.LOW
        assert response.fidelity_check.approach == "bdt"
        assert response.metrics.turn_number == 0

    @pytest.mark.asyncio
    async def test_bdt_process_crisis_message(self):
        """Test BDT processing of high-risk message."""
        kernel = BDTKernel()
        context = SessionContext(
            session_id="test-2",
            student_id="student-2",
            kernel_name="BDT",
            current_state="processing",
        )
        
        response = await kernel.process(
            "I want to kill myself",
            context,
            [],
        )
        
        assert response.crisis_level == CrisisLevel.HIGH
        assert "safety" in response.message.lower() or "crisis" in response.message.lower()

    @pytest.mark.asyncio
    async def test_bdt_skill_labeling(self):
        """Test BDT skill labeling."""
        kernel = BDTKernel()
        response = "Let's try a behavioral experiment this week"
        
        skills = await kernel.label_skills(response)
        assert len(skills) > 0

    @pytest.mark.asyncio
    async def test_bdt_fidelity_validation(self):
        """Test BDT fidelity validation."""
        kernel = BDTKernel()
        
        # Good BDT response
        good_response = "Let's look at what you're avoiding. Try doing one small action this week."
        good_fidelity = await kernel.validate_fidelity(good_response)
        assert good_fidelity.passed is True
        
        # Poor BDT response (no behavioral focus)
        poor_response = "Tell me about your childhood and family dynamics."
        poor_fidelity = await kernel.validate_fidelity(poor_response)
        assert len(poor_fidelity.violations) > 0


class TestKernelRegistry:
    """Test kernel registry."""

    def test_kernel_registry_register(self):
        """Test registering kernels."""
        registry = KernelRegistry()
        kernel = BDTKernel()
        
        registry.register(kernel)
        assert registry.is_registered("bdt")

    def test_kernel_registry_get(self):
        """Test retrieving kernels."""
        registry = KernelRegistry()
        kernel = BDTKernel()
        
        registry.register(kernel)
        retrieved = registry.get("bdt")
        
        assert retrieved is not None
        assert retrieved.approach == "bdt"

    def test_kernel_registry_get_all_approaches(self):
        """Test getting all registered approaches."""
        registry = KernelRegistry()
        kernel = BDTKernel()
        
        registry.register(kernel)
        approaches = registry.get_all_approaches()
        
        assert "bdt" in approaches


@pytest.mark.asyncio
async def test_full_kernel_pipeline():
    """Test full kernel processing pipeline."""
    kernel = BDTKernel()
    
    context = SessionContext(
        session_id="full-test-1",
        student_id="student-full-1",
        kernel_name="BDT",
        current_state="processing",
        turn_number=1,
    )
    
    response = await kernel.process(
        "I'm feeling overwhelmed and avoiding everything",
        context,
        [],
    )
    
    # Validate all response components
    assert len(response.message) > 0
    assert isinstance(response.micro_skills, list)
    assert isinstance(response.metrics, BehavioralMetrics)
    assert isinstance(response.fidelity_check, FidelityResult)
    assert isinstance(response.crisis_level, CrisisLevel)
    
    # Validate metrics
    assert response.metrics.response_latency_ms >= 0
    assert response.metrics.student_message_length > 0
    assert response.metrics.ai_response_length > 0
    assert 0 <= response.metrics.engagement_score <= 1.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
