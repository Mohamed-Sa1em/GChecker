# gcheck

A small checker for a strict, statically typed subset of Python, built on the
standard library `ast` module. It is an independent learning project inspired by
the public GCULpy language reference. It is not Google's compiler.

## Run it

    python -m gcheck examples/bad_contract.py
    pytest

Exit codes: 0 clean, 1 rule violations found, 2 syntax error.

## Layout

    gcheck/core.py    Diagnostic, Rule base class, check_source()
    gcheck/rules.py   the rules (two worked examples, the rest are yours)
    gcheck/cli.py     argument parsing and output
    tests/            pytest suite
    examples/         a clean contract and a deliberately broken one

## Adding a rule

1. Run `python -c "import ast; print(ast.dump(ast.parse(open('x.py').read()), indent=2))"`
   on a snippet that breaks the rule and read the tree.
2. Subclass `Rule`, set `rule_id` and `description`, add `visit_<NodeName>`.
3. Add the class to `ALL_RULES`.
4. Add tests: one clean snippet and at least two violating snippets.

## Design notes and limits

Fill this in as you build (see the project log template in the plan doc).
