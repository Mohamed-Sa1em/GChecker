import textwrap
from pathlib import Path

import pytest

from gcheck.core import check_source

EXAMPLES = Path(__file__).parent.parent / "examples"


def rule_ids(source: str) -> list[str]:
    return [d.rule_id for d in check_source(textwrap.dedent(source))]


@pytest.mark.parametrize(
    "source, expected",
    [
        ("while True:\n    pass\n", ["R001"]),
        ("x = 1\nwhile x < 3:\n    x += 1\n", ["R001"]),
        ("for i in range(3):\n    pass\n", []),
        ("x = 4 / 2\n", ["R002"]),
        ("x = 4\nx /= 2\n", ["R002"]),
        ("x = 4 // 2\n", []),
        # nested: a while inside a for must still be found (generic_visit)
        ("for i in range(3):\n    while True:\n        pass\n", ["R001"]),
    ],
)
def test_rules(source: str, expected: list[str]) -> None:
    assert rule_ids(source) == expected


def test_line_and_column_are_reported() -> None:
    diagnostics = check_source("x = 1\nwhile True:\n    pass\n")
    assert (diagnostics[0].lineno, diagnostics[0].col) == (2, 0)


def test_good_example_is_clean() -> None:
    source = (EXAMPLES / "good_contract.py").read_text(encoding="utf-8")
    assert check_source(source) == []


def test_bad_example_reports_problems() -> None:
    source = (EXAMPLES / "bad_contract.py").read_text(encoding="utf-8")
    assert {d.rule_id for d in check_source(source)} >= {"R001", "R002"}


def test_syntax_error_is_raised() -> None:
    with pytest.raises(SyntaxError):
        check_source("def broken(:\n")


# TODO: add one good case and at least two bad cases per new rule you write.
