"""Text rendering for N-Queens solutions."""

from __future__ import annotations

from collections.abc import Sequence

from lupaxa.nqueens.exceptions import InvalidSolutionError


def render(solution: Sequence[int]) -> str:
    """Return ``solution`` drawn as an ASCII grid, with ``Q`` marking each queen.

    The board has as many rows and columns as ``solution`` has entries.
    The result has no trailing newline.

    Raises
    ------
    InvalidSolutionError
        If ``solution`` is empty or a column is outside the board.
    """
    size = len(solution)
    if size == 0:
        raise InvalidSolutionError("solution must place at least one queen")
    border = "+---" * size + "+"
    lines = [border]
    for column in solution:
        if isinstance(column, bool) or not isinstance(column, int) or not 0 <= column < size:
            raise InvalidSolutionError(f"column must be between 0 and {size - 1}, got {column!r}")
        cells = ["Q" if index == column else " " for index in range(size)]
        lines.append("| " + " | ".join(cells) + " |")
        lines.append(border)
    return "\n".join(lines)
