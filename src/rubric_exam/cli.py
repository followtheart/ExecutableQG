import argparse
import pathlib
from .generator import generate_exam
from .verifier import verify_solutions

def main():
    parser = argparse.ArgumentParser(prog="rubric-exam")
    sub = parser.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("generate", help="Generate an exam from a spec")
    g.add_argument("--spec", required=True, help="Path to exam spec YAML")
    g.add_argument("--out", required=True, help="Path to write generated exam YAML")
    g.add_argument("--seed", type=int, default=0, help="Random seed")

    v = sub.add_parser("verify", help="Verify solutions against an exam rubric")
    v.add_argument("--exam", required=True, help="Path to generated exam YAML")
    v.add_argument("--solutions", required=True, help="Path to student solutions YAML")
    v.add_argument("--report", default="", help="Optional path to write a JSON report")

    args = parser.parse_args()
    if args.cmd == "generate":
        out = pathlib.Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        generate_exam(args.spec, args.out, seed=args.seed)
        print(f"Wrote exam to {args.out}")
    elif args.cmd == "verify":
        result = verify_solutions(args.exam, args.solutions, report_path=args.report or None)
        print(f"Total score: {result['total_scored']} / {result['total_points']}")
        for r in result["per_question"]:
            print(f"- {r['id']}: {r['scored']} / {r['points']}")