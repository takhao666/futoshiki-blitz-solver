# futoshiki-blitz-solver

[![make.fun · u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/takhao666/futoshiki-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/takhao666/futoshiki-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

# Futoshiki Blitz: Fastest Inequality Grid Solver

`main.py` (Python 3.13, standard library only) reads a batch of Futoshiki
puzzles from `/input/<id>.in` and writes the solved grids to
`/output/<id>.out`.

How it stays fast:

- Each cell's candidates are a bitmask; a work queue propagates every
  shrinkage instead of rescanning the grid.
- A settled cell removes its value from its row and column peers.
- Every inequality `a < b` pushes bounds through empty cells both ways:
  `b` keeps only values above `a`'s minimum, `a` only values below `b`'s
  maximum — so chains of inequalities prune before any guessing.
- Search branches on the cell with the fewest candidates (MRV), copying the
  64-int domain list per guess.

Verified against the kit's brief, edges and practice cases (31 puzzles,
byte-identical output, ~84 ms locally including interpreter start).

## License

MIT — see `LICENSE`.
