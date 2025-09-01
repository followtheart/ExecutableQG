from typing import Dict, Any, Tuple, List
from sympy import sympify, simplify
from sympy.core.sympify import SympifyError

def check_mcq(student_answer: str, check: Dict[str, Any]) -> Tuple[float, str]:
    correct = str(check["correct_option"]).strip().lower()
    ans = str(student_answer).strip().lower()
    ok = ans == correct
    return (1.0 if ok else 0.0, "correct" if ok else f"expected {correct}, got {ans}")

def check_math_equivalence(student_answer: str, check: Dict[str, Any]) -> Tuple[float, str]:
    # Accept expression equivalence or numeric equality at probe points
    ref = check.get("reference_expr") or ""
    if not ref:
        return 0.0, "No reference_expr provided in rubric"
    try:
        a = sympify(student_answer)
        b = sympify(ref)
    except SympifyError as e:
        return 0.0, f"Invalid expression: {e}"
    try:
        eq = simplify(a - b) == 0
    except Exception:
        eq = False
    return (1.0 if eq else 0.0, "equivalent" if eq else f"not equivalent to {ref}")

def check_keywords(student_answer: str, check: Dict[str, Any]) -> Tuple[float, str]:
    required: List[str] = [str(x).lower() for x in check.get("keywords", [])]
    text = (student_answer or "").lower()
    present = [k for k in required if k in text]
    frac = len(present) / max(1, len(required))
    missing = [k for k in required if k not in present]
    msg = f"present: {present}" + (f"; missing: {missing}" if missing else "")
    return frac, msg