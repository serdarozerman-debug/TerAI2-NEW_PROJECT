"""Micro-skill taxonomy loader and labeler."""

import json
import re
import logging
from pathlib import Path
from typing import Dict, List, Optional
from pydantic import BaseModel
from .base import SkillLabel

logger = logging.getLogger(__name__)


class Skill(BaseModel):
    """Single micro-skill definition."""
    id: str
    name: str
    definition: str
    approaches: List[str]
    pattern_keywords: List[str]
    anti_patterns: List[str]
    nlp_features: Dict[str, bool]
    examples: List[str]


class SkillTaxonomy:
    """Load and query skill taxonomy."""

    def __init__(self, json_path: Optional[str] = None):
        self.skills: Dict[str, Skill] = {}
        if json_path is None:
            json_path = Path(__file__).parent.parent.parent.parent / "data" / "micro_skill_taxonomy.json"
        self._load_from_json(str(json_path))

    def _load_from_json(self, path: str) -> None:
        """Load taxonomy from JSON file."""
        try:
            with open(path, "r") as f:
                data = json.load(f)
            for skill_data in data.get("skills", []):
                skill = Skill(**skill_data)
                self.skills[skill.id] = skill
            logger.info(f"Loaded {len(self.skills)} skills from {path}")
        except Exception as e:
            logger.error(f"Failed to load taxonomy from {path}: {e}")
            raise

    def get_skill(self, skill_id: str) -> Optional[Skill]:
        """Retrieve skill definition."""
        return self.skills.get(skill_id)

    def get_skills_by_approach(self, approach: str) -> List[Skill]:
        """Filter skills by therapeutic approach."""
        if approach == "all":
            return list(self.skills.values())
        return [s for s in self.skills.values() if approach in s.approaches]

    def get_all_approaches(self) -> List[str]:
        """Get list of all approaches."""
        approaches = set()
        for skill in self.skills.values():
            approaches.update(skill.approaches)
        return sorted(list(approaches))

    def get_all_skills(self) -> List[Skill]:
        """Get all skills."""
        return list(self.skills.values())


class MicroSkillLabeler:
    """Label AI responses with micro-skills."""

    def __init__(self, taxonomy: Optional[SkillTaxonomy] = None):
        self.taxonomy = taxonomy or SkillTaxonomy()
        self.confidence_threshold = 0.6

    async def label_response(
        self,
        response: str,
        approach: str = "all",
        max_skills: int = 8,
    ) -> List[SkillLabel]:
        """
        Label response with micro-skills.

        Args:
            response: AI response text
            approach: Therapeutic approach (bdt, psychodynamic, etc.)
            max_skills: Maximum number of skills to return

        Returns:
            List of SkillLabel with confidence scores
        """
        if not response or len(response.strip()) < 10:
            return []

        response_lower = response.lower()
        scores: Dict[str, tuple[str, float]] = {}

        for skill in self.taxonomy.get_skills_by_approach(approach):
            confidence = self._score_skill(response_lower, skill)
            if confidence >= self.confidence_threshold:
                scores[skill.id] = (skill.name, confidence)

        # Sort by confidence, return top N
        ranked = sorted(scores.items(), key=lambda x: x[1][1], reverse=True)

        return [
            SkillLabel(skill_id=s_id, name=name, confidence=conf)
            for s_id, (name, conf) in ranked[:max_skills]
        ]

    def _score_skill(self, response: str, skill: Skill) -> float:
        """Score a skill based on response text."""
        keyword_score = self._keyword_match(response, skill)
        
        # For simplicity, only use keyword matching in initial version
        # Semantic matching (embeddings) would be added later
        return keyword_score

    def _keyword_match(self, response: str, skill: Skill) -> float:
        """Match response to skill via keywords."""
        if not skill.pattern_keywords:
            return 0.0

        keywords = skill.pattern_keywords
        anti_patterns = skill.anti_patterns

        # Count keyword hits (whole-word matches, case-insensitive)
        hits = 0
        for kw in keywords:
            # Use word boundary regex for better matching
            pattern = rf"\b{re.escape(kw)}\b"
            if re.search(pattern, response, re.IGNORECASE):
                hits += 1

        # Count anti-pattern matches (penalize)
        misses = 0
        for ap in anti_patterns:
            pattern = rf"\b{re.escape(ap)}\b"
            if re.search(pattern, response, re.IGNORECASE):
                misses += 1

        # Confidence: (hits - misses) / len(keywords), clamped to [0, 1]
        if len(keywords) == 0:
            return 0.0

        confidence = max(0.0, (hits - misses) / len(keywords))
        return min(confidence, 1.0)

    def get_skill_info(self, skill_id: str) -> Optional[Dict]:
        """Get metadata for a skill."""
        skill = self.taxonomy.get_skill(skill_id)
        if not skill:
            return None
        return {
            "id": skill.id,
            "name": skill.name,
            "definition": skill.definition,
            "approaches": skill.approaches,
        }


# Global taxonomy instance
_global_taxonomy: Optional[SkillTaxonomy] = None
_global_labeler: Optional[MicroSkillLabeler] = None


def get_taxonomy() -> SkillTaxonomy:
    """Get global skill taxonomy instance."""
    global _global_taxonomy
    if _global_taxonomy is None:
        _global_taxonomy = SkillTaxonomy()
    return _global_taxonomy


def get_labeler() -> MicroSkillLabeler:
    """Get global micro-skill labeler instance."""
    global _global_labeler
    if _global_labeler is None:
        _global_labeler = MicroSkillLabeler(get_taxonomy())
    return _global_labeler
