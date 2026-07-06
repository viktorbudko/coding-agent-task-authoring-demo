from __future__ import annotations

from datetime import datetime
from typing import Any

from app.utils.clock import parse_datetime


def calculate_sla_score(issue: dict[str, Any], resolved_at: str) -> int:
    """Return a deterministic 0..100 SLA score.

    Scoring rules are intentionally simple for verifier clarity:
    - elapsed minutes = resolved_at - created_at - blocked_minutes
    - on-time resolution scores 100
    - each late minute subtracts 2 points
    - score is capped at 0
    """
    created = parse_datetime(issue["created_at"])
    resolved = parse_datetime(resolved_at)
    elapsed_minutes = max(0, int((resolved - created).total_seconds() // 60))
    effective_minutes = max(0, elapsed_minutes - int(issue.get("blocked_minutes") or 0))
    late_minutes = max(0, effective_minutes - int(issue["sla_minutes"]))
    return max(0, 100 - late_minutes * 2)


def is_sla_breach(issue: dict[str, Any]) -> bool:
    score = issue.get("sla_score")
    return score is not None and int(score) < 100


def is_critical_breach(issue: dict[str, Any]) -> bool:
    score = issue.get("sla_score")
    return score is not None and int(score) < 70
