"""Bitmask backtracking solver for the N-Queens puzzle.

Each search step places one queen in the next row. Three integers record
the squares under attack in that row: one for columns and one for each
diagonal direction. Bit 0 is the leftmost column.
"""

from __future__ import annotations

from collections.abc import Iterator

from lupaxa.nqueens.exceptions import InvalidSizeError

Solution = tuple[int, ...]
"""The zero-based column of the queen in each row, from top to bottom."""


def count_solutions(size: int) -> int:
    """Return the number of solutions for a board of ``size`` by ``size``.

    Raises
    ------
    InvalidSizeError
        If ``size`` is not a positive integer.
    """
    full = _full_mask(size)

    def count(columns: int, left: int, right: int) -> int:
        if columns == full:
            return 1
        total = 0
        free = full & ~(columns | left | right)
        while free:
            queen = free & -free
            free ^= queen
            total += count(columns | queen, ((left | queen) << 1) & full, (right | queen) >> 1)
        return total

    return count(0, 0, 0)


def solve(size: int) -> Iterator[Solution]:
    """Return an iterator over every solution for a board of ``size`` by ``size``.

    Solutions are found as they are requested and arrive in ascending order.

    Raises
    ------
    InvalidSizeError
        If ``size`` is not a positive integer.
    """
    return _search(_full_mask(size))


def _search(full: int) -> Iterator[Solution]:
    placed: list[int] = []

    def place(columns: int, left: int, right: int) -> Iterator[Solution]:
        if columns == full:
            yield tuple(placed)
            return
        free = full & ~(columns | left | right)
        while free:
            queen = free & -free
            free ^= queen
            placed.append(queen.bit_length() - 1)
            yield from place(columns | queen, ((left | queen) << 1) & full, (right | queen) >> 1)
            placed.pop()

    return place(0, 0, 0)


def _full_mask(size: int) -> int:
    if isinstance(size, bool) or not isinstance(size, int) or size < 1:
        raise InvalidSizeError(f"board size must be a positive integer, got {size!r}")
    return (1 << size) - 1
