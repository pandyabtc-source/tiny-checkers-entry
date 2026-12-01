# tiny-checkers-01 entry

An 8x8 English draughts engine in a single Python 3.13 file (standard
library only, no model calls). Iterative-deepening alpha-beta search with
a fixed node budget (deterministic, no clock), a transposition table,
capture extensions, and a material + piece-square evaluation.

The engine talks to the make.fun env at MAKEFUN_ENV_URL and plays the
trial's games one after another.
