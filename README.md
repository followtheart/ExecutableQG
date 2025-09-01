# Rubric-first Controllable Generation of Graduate-level ML Exams with Executable Verification

This project provides:
- Rubric-first exam specification (controllable difficulty, topics, and formats).
- Generation of an exam artifact from a spec (pluggable LLM; offline stub available).
- Executable verification of student submissions against rubric criteria:
  - Multiple-choice correctness
  - Symbolic math equivalence (via SymPy)
  - Keyword presence for short answers

Quick start
- Python 3.10+
- pip install -e . (from repo root)

Commands
- Generate an exam from a spec:
  python -m rubric_exam generate --spec examples/exam_spec.yaml --out out/exam.yaml --seed 123

- Verify student solutions against the rubric:
  python -m rubric_exam verify --exam out/exam.yaml --solutions examples/solutions.yaml

Notes
- LLM is optional. By default, generation uses deterministic templates in the spec.
- Add an LLM provider by implementing Provider in src/rubric_exam/llm.py and setting env REX_LLM=provider_name.

Roadmap
- Code-question verification via unit test harnesses
- LLM-assisted rubric scoring for long-form answers (with safety rails)
- Difficulty calibration and item bank management