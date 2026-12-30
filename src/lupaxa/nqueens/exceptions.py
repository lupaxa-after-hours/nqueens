"""Public exceptions for the N-Queens solver."""

from __future__ import annotations


class NQueensError(Exception):
    """Base application error."""


class InvalidSizeError(NQueensError, ValueError):
    """Board size is not a positive integer."""


class InvalidSolutionError(NQueensError, ValueError):
    """Solution cannot be drawn on a board."""
