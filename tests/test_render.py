"""Board rendering."""

from __future__ import annotations

import pytest

from lupaxa.nqueens import InvalidSolutionError, render


def test_render_draws_a_grid() -> None:
    """Each queen appears in its own row and column."""
    expected = "\n".join(
        [
            "+---+---+---+---+",
            "|   | Q |   |   |",
            "+---+---+---+---+",
            "|   |   |   | Q |",
            "+---+---+---+---+",
            "| Q |   |   |   |",
            "+---+---+---+---+",
            "|   |   | Q |   |",
            "+---+---+---+---+",
        ]
    )
    assert render((1, 3, 0, 2)) == expected


@pytest.mark.parametrize("solution", [(), (1,), (-1,), (0, 2), ("0",)])
def test_render_rejects_bad_solutions(solution) -> None:
    """A solution that does not fit the board is an error."""
    with pytest.raises(InvalidSolutionError):
        render(solution)
