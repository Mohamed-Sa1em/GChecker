"""Rules. Two are fully worked examples; the rest are for you to write.

Every rule is a small ast.NodeVisitor. Add new rules to ALL_RULES at the bottom.
Rule IDs: R001-R009 come from the language page you pasted; R1xx are your own
additions. See the task sheet in the project plan doc.
"""
from __future__ import annotations

import ast

from .core import Rule


class NoWhileLoops(Rule):
    """R001 (worked example): while loops are not allowed."""

    rule_id = "R001"
    description = "while loops are not allowed; use for over a finite container or range()"

    def visit_While(self, node: ast.While) -> None:
        self.report(node, "while loops are not allowed")
        self.generic_visit(node)  # still look inside the loop body


class NoTrueDivision(Rule):
    """R002 (worked example): '/' and '/=' are not allowed (they produce floats)."""

    rule_id = "R002"
    description = "true division (/) is not allowed; use // for integer division"

    def visit_BinOp(self, node: ast.BinOp) -> None:
        if isinstance(node.op, ast.Div):
            self.report(node, "true division (/) is not allowed; use //")
        self.generic_visit(node)

    def visit_AugAssign(self, node: ast.AugAssign) -> None:
        if isinstance(node.op, ast.Div):
            self.report(node, "true division (/=) is not allowed; use //=")
        self.generic_visit(node)


# TODO (Phase 3-5): write these yourself. Suggested IDs:
#   R003 NoFloatOrComplex       float/complex literals and float/complex annotations
#   R004 IntLiteralInRange      -2**63 <= literal <= 2**63 - 1 (watch unary minus)
#   R005 NoAsync                async def, await, async for, async with
#   R006 OnlyContractClasses    classes must subclass gcul.Contract or gcul.ContractInterface
#   R007 AllAnnotated           every parameter (except self) and return value has an annotation
#   R008 FieldsDeclared         self.x assigned only if x is declared at class level
#   R009 InitAssignsAllFields   __init__ assigns every declared contract field
#   R010 NoMutableInPublicSignatures  list/dict in public method signatures
#   R011 ConcreteContainerTypes bare list/dict or dict[str, Any] not allowed
#   R012 NoRecursion            call graph over self.method() calls, report the cycle


ALL_RULES: list[type[Rule]] = [
    NoWhileLoops,
    NoTrueDivision,
]
