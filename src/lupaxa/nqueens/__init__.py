"""Solve the N-Queens puzzle."""

from __future__ import annotations

from .exceptions import InvalidSizeError, InvalidSolutionError, NQueensError
from .render import render
from .solver import Solution, count_solutions, solve
from .version import __version__, get_version

__all__ = [
    "InvalidSizeError",
    "InvalidSolutionError",
    "NQueensError",
    "Solution",
    "__version__",
    "count_solutions",
    "get_version",
    "render",
    "solve",
]
