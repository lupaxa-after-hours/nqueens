"""Solver behaviour."""

from __future__ import annotations

from itertools import combinations

import pytest

from lupaxa.nqueens import InvalidSizeError, count_solutions, solve

KNOWN_COUNTS = [(1, 1), (2, 0), (3, 0), (4, 2), (5, 10), (6, 4), (7, 40), (8, 92), (9, 352), (10, 724)]


@pytest.mark.parametrize(("size", "expected"), KNOWN_COUNTS)
def test_count_matches_known_totals(size: int, expected: int) -> None:
    """Counting agrees with the published totals."""
    assert count_solutions(size) == expected


@pytest.mark.parametrize(("size", "expected"), KNOWN_COUNTS)
def test_solutions_are_valid_and_distinct(size: int, expected: int) -> None:
    """Every solution fills the board and no two queens attack each other."""
    solutions = list(solve(size))
    assert len(solutions) == expected
    assert len(set(solutions)) == expected
    for solution in solutions:
        assert sorted(solution) == list(range(size))
        for (row_a, col_a), (row_b, col_b) in combinations(enumerate(solution), 2):
            assert abs(row_a - row_b) != abs(col_a - col_b)


def test_solutions_arrive_in_ascending_order() -> None:
    """The order is fixed."""
    assert list(solve(4)) == [(1, 3, 0, 2), (2, 0, 3, 1)]
    solutions = list(solve(8))
    assert solutions == sorted(solutions)


def test_first_solution_does_not_need_the_whole_search() -> None:
    """A board far too large to enumerate still yields its first solution."""
    assert len(next(solve(20))) == 20


def test_interleaved_iterators_are_independent() -> None:
    """Two searches do not share state."""
    first, second = solve(6), solve(6)
    next(first)
    assert list(zip(first, second, strict=False)) == list(zip(list(solve(6))[1:], solve(6), strict=False))


@pytest.mark.parametrize("size", [0, -1, True, 4.0, "8", None])
def test_invalid_size_is_rejected(size) -> None:
    """Both entry points reject a bad size immediately."""
    with pytest.raises(InvalidSizeError):
        count_solutions(size)
    with pytest.raises(InvalidSizeError):
        solve(size)
