"""Freeze the eval fixtures and v1's ground truth.

    python -m evals.freeze                         # rebuild synthetic fixtures and expected/
    python -m evals.freeze --expected-only         # recompute expected/ from the fixtures on disk
    python -m evals.freeze --child 42 --name pilot_family_1   # freeze a real child into fixtures/private/

Only rebuild expected/ when you mean to change the benchmark (e.g. a deliberate rule-layer
change). tests/test_eval_fixtures.py fails when the rule layer drifts from it.
"""

import argparse
import json

from . import fixtures


def write_expected(fx: fixtures.Fixture) -> None:
    fixtures.EXPECTED.mkdir(parents=True, exist_ok=True)
    path = fixtures.EXPECTED / f"{fx.name}.json"
    path.write_text(json.dumps(fixtures.ground_truth(fx), indent=2, ensure_ascii=False) + "\n")
    print(f"  expected  {path.relative_to(fixtures.ROOT.parent)}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--expected-only", action="store_true")
    p.add_argument("--child", type=int, help="freeze this child id from DATABASE_URL")
    p.add_argument("--name", help="fixture name for --child")
    args = p.parse_args()

    if args.child:
        from app.db import session
        if not args.name:
            p.error("--child needs --name")
        with session() as conn:
            path = fixtures.freeze_child(conn, args.child, args.name)
        print(f"  fixture   {path}  (private, git-ignored; read it before sharing)")
        write_expected(fixtures.load(args.name))
        return

    if args.expected_only:
        items = [fixtures.load(n) for n in fixtures.names(include_private=True)]
    else:
        items = fixtures.all_synthetic()
        for fx in items:
            print(f"  fixture   {fixtures.save(fx).relative_to(fixtures.ROOT.parent)}")
    for fx in items:
        write_expected(fx)


if __name__ == "__main__":
    main()
