[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/thanhvu261090/makefun-u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/thanhvu261090/makefun-u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

# Fastest Python 3.13 Maze Shortest-Path Solver

A bidirectional breadth-first search over a wall-padded byte grid.
It reads the mazes from the single `.in` file in `MAKEFUN_INPUT_DIR`
(default `/input`) and writes one answer per maze to the matching
`.out` file in `MAKEFUN_OUTPUT_DIR` (default `/output`): the number
of moves in a shortest 4-directional path from `S` to `E`, or `-1`
when `E` cannot be reached.

## Run it

```sh
python3 -P -s main.py
```

Standard library only, no network. Each maze's bytes become a
mutable byte grid with a wall row padded above and below; the
newline ending each row acts as the side walls, so a cell's four
neighbours are plain index offsets with no edge checks and no
wrap-around. Search expands one whole level at a time from
whichever of the S-side or E-side frontier is smaller, marking
reached cells in the grid itself. A shared distance list records
how far each reached cell is from its own side, so when an
expansion step meets a cell reached from the other side, the path
length through that cell is exact; the best meeting found while
finishing a level is the shortest path, and a frontier that runs
dry means no path exists (`-1`). Expanding the smaller frontier
keeps open grids, perfect mazes and long serpentine corridors
close to half the work of a one-ended search, and an exit shut in
by walls is settled as soon as its small side is exhausted.
