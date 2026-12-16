"""Command line entry point: python -m gcheck path/to/file.py [more files]."""
from __future__ import annotations

import argparse
from pathlib import Path

from .core import check_source


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="gcheck",
        description="Check Python files against a strict, GCULpy-inspired subset.",
    )
    parser.add_argument("paths", nargs="+", help="Python files to check")
    args = parser.parse_args(argv)

    exit_code = 0
    for path in args.paths:
        source = Path(path).read_text(encoding="utf-8")
        try:
            diagnostics = check_source(source, filename=path)
        except SyntaxError as exc:
            print(f"{path}:{exc.lineno or 1}:{exc.offset or 0}: E999 syntax error: {exc.msg}")
            exit_code = 2
            continue
        for diagnostic in diagnostics:
            print(diagnostic.format(path))
        if diagnostics:
            exit_code = max(exit_code, 1)
    return exit_code
