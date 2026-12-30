"""Command-line interface."""

from __future__ import annotations

import pytest

from lupaxa.nqueens import cli, get_version, render
from lupaxa.nqueens.cli import main


def _summary(output: str) -> str:
    lines = output.splitlines()
    assert lines[-1].startswith("Time: ")
    assert lines[-1].endswith("s")
    return lines[-2]


def test_default_counts_eight_queens(capsys: pytest.CaptureFixture[str]) -> None:
    """With no arguments the command counts solutions for size 8."""
    assert main([]) == 0
    output = capsys.readouterr().out
    assert len(output.splitlines()) == 2
    assert _summary(output) == "Solutions: 92"


def test_size_without_solutions(capsys: pytest.CaptureFixture[str]) -> None:
    """A board with no solutions is a normal result."""
    assert main(["3"]) == 0
    assert _summary(capsys.readouterr().out) == "Solutions: 0"


def test_show_draws_every_solution(capsys: pytest.CaptureFixture[str]) -> None:
    """--show draws and numbers each board."""
    assert main(["4", "--show"]) == 0
    output = capsys.readouterr().out
    assert f"Solution 1\n{render((1, 3, 0, 2))}\n" in output
    assert f"Solution 2\n{render((2, 0, 3, 1))}\n" in output
    assert _summary(output) == "Solutions: 2"


@pytest.mark.parametrize("flags", [["--limit", "3"], ["--show", "--limit", "3"]])
def test_limit_stops_early(flags: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    """--limit draws that many boards without searching the whole space."""
    assert main(["20", *flags]) == 0
    output = capsys.readouterr().out
    assert "Solution 3\n" in output
    assert "Solution 4\n" not in output
    assert _summary(output) == "Solutions shown: 3"


def test_limit_above_total(capsys: pytest.CaptureFixture[str]) -> None:
    """A limit larger than the total shows everything."""
    assert main(["4", "--limit", "10"]) == 0
    assert _summary(capsys.readouterr().out) == "Solutions shown: 2"


@pytest.mark.parametrize("argv", [["0"], ["-2"], ["eight"], ["--limit", "0"], ["--limit", "x"]])
def test_bad_arguments_exit_two(argv: list[str]) -> None:
    """Invalid sizes and limits are usage errors."""
    with pytest.raises(SystemExit) as caught:
        main(argv)
    assert caught.value.code == 2


def test_version(capsys: pytest.CaptureFixture[str]) -> None:
    """--version prints the package version."""
    with pytest.raises(SystemExit) as caught:
        main(["--version"])
    assert caught.value.code == 0
    assert capsys.readouterr().out == f"nqueens {get_version()}\n"


def test_interrupt_exits_130(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    """Ctrl-C ends the search cleanly."""

    def interrupt(size: int) -> int:
        raise KeyboardInterrupt

    monkeypatch.setattr(cli, "count_solutions", interrupt)
    assert main([]) == 130
    assert "nqueens: error: interrupted" in capsys.readouterr().err


def test_oversized_board_exits_one(capsys: pytest.CaptureFixture[str]) -> None:
    """A board deeper than the recursion limit is reported as an error."""
    assert main(["5000"]) == 1
    assert "nqueens: error: board is too large" in capsys.readouterr().err
