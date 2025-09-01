import yaml
from typing import Dict, Any, List
from .checks import check_mcq, check_math_equivalence, check_keywords

def _score_criterion(ans: str, crit: Dict[str, Any], qmeta: Dict[str, Any]) -> float:
    ctype = crit["check"]["type"]
    check = dict(crit["check"])
    # Allow meta to provide reference/answer_key
    if ctype == "mcq":
        if "correct_option" not in check:
            # fall back to meta answer_key
            check["correct_option"] = qmeta.get("answer_key")
        frac, _ = check_mcq(ans, check)
    elif ctype == "math":
        if "reference_expr" not in check:
            check["reference_expr"] = qmeta.get("reference_expr")
        frac, _ = check_math_equivalence(ans, check)
    elif ctype == "keywords":
        frac, _ = check_keywords(ans, check)
    else:
        frac, _ = 0.0, "unknown check type"
    return max(0.0, min(1.0, float(frac))) * float(crit["max_points"])

def verify_solutions(exam_path: str, solutions_path: str, report_path: str | None = None) -> Dict[str, Any]:
    with open(exam_path, "r") as f:
        exam = yaml.safe_load(f)
    with open(solutions_path, "r") as f:
        sols = yaml.safe_load(f)

    per_q = []
    total_points = 0.0
    total_scored = 0.0

    for q in exam["questions"]:
        qid = q["id"]
        points = float(q["points"])
        total_points += points

        ans = sols.get(qid, "")
        scored = 0.0
        for crit in q["rubric"]:
            scored += _score_criterion(ans, crit, q.get("meta", {}))
        # Cap by question points to avoid over-allocation
        scored = min(scored, points)
        per_q.append({"id": qid, "points": points, "scored": scored})
        total_scored += scored

    result = {"total_points": total_points, "total_scored": total_scored, "per_question": per_q}

    if report_path:
        import json
        with open(report_path, "w") as f:
            json.dump(result, f, indent=2)
    return result