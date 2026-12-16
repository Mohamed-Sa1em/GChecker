"""Core types: Diagnostic, the Rule base class and the runner.

You should not need to change this file until Phase 6 (output formats).
"""
from __future__ import annotations

import ast
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Diagnostic:
    """One problem found in a source file. Sorts by line, then column."""

    lineno: int
    col: int
    rule_id: str
    message: str

    def format(self, filename: str) -> str:
        return f"{filename}:{self.lineno}:{self.col}: {self.rule_id} {self.message}"


class Rule(ast.NodeVisitor):
    """Base class for every rule.

    Subclass it, set ``rule_id`` and ``description``, add ``visit_<NodeName>``
    methods, and call ``self.report(node, "message")`` for each problem.
    Remember to call ``self.generic_visit(node)`` so the visitor keeps
    descending into child nodes.
    """

    rule_id = "R000"
    description = ""

    def __init__(self) -> None:
        self.diagnostics: list[Diagnostic] = []

    def report(self, node: ast.AST, message: str) -> None:
        self.diagnostics.append(
            Diagnostic(
                lineno=getattr(node, "lineno", 1),
                col=getattr(node, "col_offset", 0),
                rule_id=self.rule_id,
                message=message,
            )
        )

    def check(self, tree: ast.AST) -> list[Diagnostic]:
        self.diagnostics = []
        self.visit(tree)
        return self.diagnostics


def check_source(
    source: str,
    rules: list[type[Rule]] | None = None,
    filename: str = "<string>",
) -> list[Diagnostic]:
    """Parse ``source`` and run every rule. Raises SyntaxError on bad syntax."""
    from .rules import ALL_RULES

    tree = ast.parse(source, filename=filename)
    found: list[Diagnostic] = []
    for rule_cls in rules if rules is not None else ALL_RULES:
        found.extend(rule_cls().check(tree))
    return sorted(found)
