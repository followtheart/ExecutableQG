import random
import yaml
from typing import Any, Dict, List
from .models import Exam, Question, Criterion
from .llm import get_provider

def _to_question(raw: Dict[str, Any]) -> Question:
    rubric: List[Criterion] = []
    for c in raw.get("rubric", []):
        rubric.append(Criterion(
            id=c["id"],
            description=c["description"],
            max_points=float(c["max_points"]),
            check=c["check"],
        ))
    return Question(
        id=raw["id"],
        qtype=raw["qtype"],
        prompt=raw["prompt"],
        points=float(raw["points"]),
        rubric=rubric,
        meta=raw.get("meta", {}),
    )

def generate_exam(spec_path: str, out_path: str, seed: int = 0):
    rng = random.Random(seed)
    with open(spec_path, "r") as f:
        spec = yaml.safe_load(f)

    provider = get_provider()
    metadata = {
        "course": spec.get("course", "Unknown Course"),
        "version": spec.get("version", "v0"),
        "seed": seed,
    }
    questions: List[Question] = []

    for item in spec["questions"]:
        context = {"seed": seed, **item.get("context", {})}
        prompt = item.get("prompt_template", "{text}").format(**context)
        # Optionally LLM-generate text; here we keep it deterministic.
        prompt = provider.generate(prompt, context)
        raw_q = {
            "id": item["id"],
            "qtype": item["qtype"],
            "prompt": prompt,
            "points": item["points"],
            "rubric": item["rubric"],
            "meta": item.get("meta", {}),
        }
        # Attach answer_key if spec provides it (used for MCQ baseline or math reference)
        if "answer_key" in item:
            raw_q["meta"]["answer_key"] = item["answer_key"]
        if "reference_expr" in item:
            raw_q["meta"]["reference_expr"] = item["reference_expr"]

        questions.append(_to_question(raw_q))

    # Serialize a portable exam YAML
    serial = {
        "metadata": metadata,
        "questions": [{
            "id": q.id,
            "qtype": q.qtype,
            "prompt": q.prompt,
            "points": q.points,
            "rubric": [{
                "id": c.id,
                "description": c.description,
                "max_points": c.max_points,
                "check": c.check,
            } for c in q.rubric],
            "meta": q.meta,
        } for q in questions]
    }
    with open(out_path, "w") as f:
        yaml.safe_dump(serial, f, sort_keys=False)