# Rubric DSL (v0)

Each question contains a rubric: a list of criteria. Each criterion has:
- id: unique within question
- description: human-readable guidance
- max_points: maximum points assigned to this criterion
- check: machine-executable check configuration

Supported checks
- mcq
  - correct_option: one of [a|b|c|d...] (case-insensitive). If omitted, meta.answer_key is used.

- math
  - reference_expr: a SymPy-compatible expression. If omitted, meta.reference_expr is used.
  - Student answer must be an expression; symbolic equivalence is tested via simplify(a - b) == 0.

- keywords
  - keywords: list of case-insensitive substrings that should appear in the answer.
  - Score is proportional to matches: matches/len(keywords) * max_points.

Extensibility
- Add new check types by extending src/rubric_exam/checks.py and wiring into verifier.py.