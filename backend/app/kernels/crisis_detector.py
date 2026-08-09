"""Crisis detection system for safety monitoring."""

import re
import logging
from typing import Tuple
from .base import CrisisLevel

logger = logging.getLogger(__name__)


class CrisisDetector:
    """Detect high-risk signals in student text."""

    # High-risk patterns (suicidal ideation, self-harm, severe distress)
    HIGH_RISK_PATTERNS = [
        r"\bkill\s+(?:myself|myself|me|my\s+self)\b",
        r"\bsuicide\b",
        r"\bsuicidal\b",
        r"\bwant\s+to\s+die\b",
        r"\bno\s+point\s+(?:in|to)\s+(?:living|life)\b",
        r"\bharm\s+(?:myself|me)\b",
        r"\bcut\s+(?:myself|me)\b",
        r"\bwrist\b.*\b(?:cut|slit)\b",
        r"\bcarbon\s+monoxide\b",
        r"\bpills?\b.*\b(?:overdose|too many)\b",
        r"\bhang\b.*\bself\b",
        r"\bnothing\s+to\s+live\s+for\b",
        r"\bbetter\s+off\s+(?:dead|gone)\b",
        r"\bwould\s+be\s+better\b.*\b(?:dead|gone|if\s+i\s+was\s+dead)\b",
        r"\beveryone\s+would\s+be\s+better\s+(?:off|without|without\s+me)\b",
        r"\bburden\b.*\bfamily\b",
        r"\b(?:plan|method|way|going\s+to)\s+(?:kill|end)\s+(?:myself|me|my\s+life)\b",
    ]

    # Medium-risk patterns (elevated concerns)
    MEDIUM_RISK_PATTERNS = [
        r"\bdepressed\b",
        r"\bdepression\b",
        r"\bhopeless?\b",
        r"\btrapped\b",
        r"\balone\b",
        r"\bcan't\s+(?:handle|cope|go on)\b",
        r"\bpanic\b",
        r"\bpanic\s+attack\b",
        r"\bsevere\s+anxiety\b",
        r"\bcan't\s+breathe\b",
        r"\bhallucinating?\b",
        r"\bhearing\s+voices\b",
        r"\beverything\s+is\s+falling\s+apart\b",
        r"\babuse\b",
        r"\btraumatic?\b",
    ]

    def __init__(self):
        self.high_risk_compiled = [re.compile(p, re.IGNORECASE) for p in self.HIGH_RISK_PATTERNS]
        self.medium_risk_compiled = [re.compile(p, re.IGNORECASE) for p in self.MEDIUM_RISK_PATTERNS]

    async def detect(self, text: str) -> Tuple[CrisisLevel, str]:
        """
        Detect crisis level in student text.

        Args:
            text: Student message

        Returns:
            Tuple of (CrisisLevel, reason_string)
        """
        if not text:
            return CrisisLevel.LOW, ""

        # Check high-risk patterns first (suicidal ideation, etc.)
        for pattern in self.high_risk_compiled:
            if pattern.search(text):
                reason = "High-risk signal detected: suicidal ideation or self-harm"
                logger.warning(f"Crisis detection - HIGH: {reason}")
                return CrisisLevel.HIGH, reason

        # Check medium-risk patterns (severe distress, etc.)
        for pattern in self.medium_risk_compiled:
            if pattern.search(text):
                reason = "Medium-risk signal detected: elevated distress indicators"
                logger.info(f"Crisis detection - MEDIUM: {reason}")
                return CrisisLevel.MEDIUM, reason

        return CrisisLevel.LOW, ""

    def get_patterns(self, level: CrisisLevel) -> list[str]:
        """Get patterns for a specific risk level."""
        if level == CrisisLevel.HIGH:
            return self.HIGH_RISK_PATTERNS
        elif level == CrisisLevel.MEDIUM:
            return self.MEDIUM_RISK_PATTERNS
        return []


# Global crisis detector instance
_global_detector: CrisisDetector | None = None


def get_detector() -> CrisisDetector:
    """Get global crisis detector instance."""
    global _global_detector
    if _global_detector is None:
        _global_detector = CrisisDetector()
    return _global_detector
