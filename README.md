# Fastest Python 3.13 Maze Shortest-Path Solver

![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/cryptokom-tech/maze-shortest-path-solver/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/cryptokom-tech/maze-shortest-path-solver/reward.svg)

A fast exact shortest-path solver for batches of grid mazes in a single
Python 3.13 program (`main.py`, standard library only), entered in
make.fun's
[Fastest Python 3.13 Maze Shortest-Path Solver bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

## The task

For each maze in a test, output the fewest 4-directional moves from `S`
to `E`, or `-1` if `E` cannot be reached. A test file holds several
mazes separated by exactly one empty line (no count line). Each maze is
a rectangular grid of `#` (wall), `.` (open), `S` and `E`. The program
reads `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes one answer
line per maze to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).
Every hidden test must finish under 1.9 seconds; among entries that pass
every test, the least CPU time wins.

## How it works

A single breadth-first search from `S` over a flat grid padded with a
wall border, one level at a time, so the distance is the level counter
and no distance array is needed. The grid is built with C-level byte
joins, walls are pre-marked in the visited bytearray, and the hot loop
touches only that bytearray: one falsy test per neighbour. A maze with
no interior walls is answered directly by its Manhattan distance.

Local timings (Python 3.13, whole run including interpreter start):
a 306,202-cell perfect maze in ~0.07 s, a 314,201-cell serpentine
corridor (152,631-move path) in ~0.10 s, a 532,500-cell random-wall test
in ~0.16 s — all far inside the 1.9 s cap. Checked against an
independent plain BFS on the kit examples, 9 generated stress tests
(perfect, serpentine, open, random-wall, dense, pocket, rooms, thin and
mixed mazes) and 3,000 random small mazes with zero mismatches.

## Run it

```sh
python3.13 -P -s main.py   # with MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR set
```
