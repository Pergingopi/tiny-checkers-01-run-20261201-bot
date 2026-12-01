# Tiny Checkers Engine

![Python 3.13](https://img.shields.io/badge/python-3.13-blue)
![stdlib only](https://img.shields.io/badge/stdlib-only-green)
![size](https://img.shields.io/badge/main.py-%E2%89%A44_KB-orange)

A checkers engine (English draughts, OpenSpiel rules) in one file of
standard-library Python, at most 4,096 bytes.

## How it plays

- Bit-free 32-square board; precomputed step/jump tables.
- Full move generation: compulsory captures, multi-jumps with the same
  piece, crowning ends the move.
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (deterministic: no clock, no unseeded randomness), transposition
  table, and capture/MVV + crowning move ordering.
- Evaluation: material (man 100, king 250), piece-square terms for
  advancement, centre and back-rank guard, plus a trade-when-ahead term.

## Protocol

Talks to the env at `$MAKEFUN_ENV_URL` only: `POST /game`, `/move`,
`/resign`. If a move is refused it falls back to another legal move
from the env's own `legal_moves`.

## Run

    python3 main.py

## Licence

MIT — see LICENSE.
