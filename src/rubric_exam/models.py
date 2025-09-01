from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional

@dataclass
class Criterion:
    id: str
    description: str
    max_points: float
    check: Dict[str, Any]  # {'type': 'mcq'|'math'|'keywords', ...}

@dataclass
class Question:
    id: str
    qtype: str  # 'mcq'|'math'|'short'
    prompt: str
    points: float
    rubric: List[Criterion]
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Exam:
    metadata: Dict[str, Any]
    questions: List[Question]