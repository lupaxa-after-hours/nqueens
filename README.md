<p align="center">
  <a href="https://github.com/lupaxa-after-hours">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/after-hours/readme-logo.png" alt="After Hours" />
  </a>
</p>

<h1 align="center">NQueens</h1>

Solve the N-Queens puzzle: place N queens on an N by N chessboard so that
no two queens share a row, a column, or a diagonal. The same package is a
Python library and a command.

The import path is `lupaxa.nqueens`. The console scripts are `nqueens` and
`lupaxa-nqueens`.

## Install

```bash
pip install lupaxa-nqueens
```

Requires Python 3.11 or newer. The standard library is enough.

From a checkout of this repository:

```bash
pip install -e ".[dev]"
```

## Command Line

The command counts the solutions and reports how long the search took.

```bash
nqueens
nqueens 10
nqueens 4 --show
nqueens 12 --limit 3
python -m lupaxa.nqueens 6
```

`lupaxa-nqueens` is the same command.

| Argument    | Meaning                                                         |
| ----------- | --------------------------------------------------------------- |
| `size`      | Board size. The default is 8.                                   |
| `--show`    | Draw each solution                                              |
| `--limit N` | Draw at most N solutions and stop searching. Implies `--show`.  |
| `--version` | Print the version and exit                                      |

With `--limit`, the search stops early, so the command reports the number
of solutions shown and does not work out the total. Press Ctrl-C to stop a
long search.

## Library

```python
from lupaxa.nqueens import count_solutions, render, solve

print(count_solutions(8))  # 92

first = next(solve(4))  # (1, 3, 0, 2)
print(render(first))
```

-   `count_solutions(size)` returns the number of solutions without storing
    them.
-   `solve(size)` returns an iterator. Each solution is a tuple holding the
    zero-based column of the queen in each row. Solutions are found as you
    ask for them, always in the same ascending order.
-   `render(solution)` returns the board drawn as an ASCII grid.

A size that is not a positive integer raises `InvalidSizeError`. A solution
that does not fit on the board raises `InvalidSolutionError`. Both derive
from `NQueensError` and `ValueError`.

## How it Works

The solver places one queen per row with backtracking. Three bitmasks track
the columns and diagonals under attack, so checking a square takes constant
time. The work still grows quickly with the board size: size 12 has 14,200
solutions and size 14 has 365,596.

<a href="https://github.com/the-lupaxa-project">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
