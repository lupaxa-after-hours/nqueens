"""Command-line interface for lupaxa.nqueens."""

from __future__ import annotations

import argparse
import os
import sys
from collections.abc import Sequence
from itertools import islice
from time import perf_counter

from lupaxa.nqueens.exceptions import NQueensError
from lupaxa.nqueens.render import render
from lupaxa.nqueens.solver import count_solutions, solve
from lupaxa.nqueens.version import get_version

DEFAULT_SIZE = 8


def build_parser() -> argparse.ArgumentParser:
    """Return the nqueens argument parser."""
    parser = argparse.ArgumentParser(prog="nqueens", description="Place N queens on an N by N chessboard so that no two queens attack each other.")
    parser.add_argument("size", nargs="?", type=_positive_int, default=DEFAULT_SIZE, help=f"Board size. The default is {DEFAULT_SIZE}.")
    parser.add_argument("--show", action="store_true", help="Draw each solution.")
    parser.add_argument("--limit", type=_positive_int, metavar="N", help="Draw at most N solutions and stop searching. Implies --show.")
    parser.add_argument("--version", action="version", version=f"nqueens {get_version()}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    try:
        return _run(argv)
    except KeyboardInterrupt:
        print("nqueens: error: interrupted", file=sys.stderr)
        return 130
    except BrokenPipeError:
        return _silence_broken_pipe()
    except RecursionError:
        print("nqueens: error: board is too large to search", file=sys.stderr)
        return 1
    except NQueensError as exc:
        print(f"nqueens: error: {exc}", file=sys.stderr)
        return 1


def _run(argv: Sequence[str] | None) -> int:
    args = build_parser().parse_args(list(argv) if argv is not None else None)
    start = perf_counter()
    found = _show(args.size, args.limit) if args.show or args.limit is not None else count_solutions(args.size)
    elapsed = perf_counter() - start
    label = "Solutions" if args.limit is None else "Solutions shown"
    print(f"{label}: {found}")
    print(f"Time: {elapsed:.3f}s")
    sys.stdout.flush()
    return 0


def _show(size: int, limit: int | None) -> int:
    shown = 0
    for solution in islice(solve(size), limit):
        shown += 1
        print(f"Solution {shown}")
        print(render(solution))
        print()
    return shown


def _positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"{value!r} is not an integer") from exc
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def _silence_broken_pipe() -> int:
    """Point stdout at ``/dev/null`` so process shutdown does not raise again."""
    try:
        fd = sys.stdout.fileno()
    except (AttributeError, OSError, ValueError):
        return 0
    try:
        devnull = os.open(os.devnull, os.O_WRONLY)
    except OSError:
        return 0
    try:
        os.dup2(devnull, fd)
    except OSError:
        return 0
    finally:
        os.close(devnull)
    return 0
