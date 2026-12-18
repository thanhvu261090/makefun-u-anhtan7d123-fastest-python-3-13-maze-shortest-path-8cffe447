"""Fastest Python 3.13 maze shortest-path solver (make.fun entry).

Reads the single ``<id>.in`` file from ``MAKEFUN_INPUT_DIR`` (default
``/input``) and writes ``<id>.out`` into ``MAKEFUN_OUTPUT_DIR`` (default
``/output``).  Standard library only, no network.

The input holds one or more grid mazes separated by one empty line.
Each maze is rows of ``#`` (wall), ``.`` (open), ``S`` (start) and
``E`` (exit).  For every maze, in order, the output holds one line:
the number of moves in a shortest 4-directional path from S to E,
or ``-1`` when E cannot be reached.

Method: bidirectional breadth-first search, one whole level at a
time, always expanding the smaller frontier.  The maze bytes become
a mutable byte grid padded with a wall row above and below; the
newline at each row end is itself a wall, so the four neighbours of
a cell are simply ``u-1``, ``u+1``, ``u-w`` and ``u+w`` with no edge
or wrap-around checks.  Cells reached from S and from E are marked
1 and 2 in the grid; a shared distance list records each reached
cell's distance from its own side, so when an expansion step meets
a cell marked by the other side the path length through that cell
is exact.  The best meeting found while finishing a level is the
shortest path: any shorter path would contain a cell reached from
both sides within the levels already expanded, and the second side
to reach that cell would have reported a meeting no longer than it.
"""

import os

WALL = 35   # '#'
OPEN = 46   # '.'
START = 83  # 'S'
EXIT = 69   # 'E'


def solve_maze(chunk):
    """Return the shortest S-to-E path length for one maze, or -1."""
    nl = chunk.find(b"\n")
    cols = nl if nl >= 0 else len(chunk)
    width = cols + 1  # row stride, counting the newline wall
    pad = b"#" * width
    grid = bytearray(pad + chunk + pad)
    start = grid.find(START)  # bytearray.find takes an int in 3.13
    exit_ = grid.find(EXIT)
    grid[start] = 1
    grid[exit_] = 2
    dist = [0] * len(grid)

    front_a = [start]
    front_b = [exit_]
    depth_a = 0
    depth_b = 0
    mark_a = 1
    mark_b = 2

    while front_a and front_b:
        # Expand the smaller frontier; marks and depths travel with it.
        if len(front_b) < len(front_a):
            front_a, front_b = front_b, front_a
            depth_a, depth_b = depth_b, depth_a
            mark_a, mark_b = mark_b, mark_a
        nd = depth_a + 1
        nxt = []
        append = nxt.append
        best = -1
        # Neighbour checks unrolled: no tuple is built per cell, and
        # the grid/dist locals stay in registers across the level.
        for u in front_a:
            v = u - 1
            c = grid[v]
            if c == OPEN:
                grid[v] = mark_a
                dist[v] = nd
                append(v)
            elif c == mark_b:
                cand = nd + dist[v]
                if best < 0 or cand < best:
                    best = cand
            v = u + 1
            c = grid[v]
            if c == OPEN:
                grid[v] = mark_a
                dist[v] = nd
                append(v)
            elif c == mark_b:
                cand = nd + dist[v]
                if best < 0 or cand < best:
                    best = cand
            v = u - width
            c = grid[v]
            if c == OPEN:
                grid[v] = mark_a
                dist[v] = nd
                append(v)
            elif c == mark_b:
                cand = nd + dist[v]
                if best < 0 or cand < best:
                    best = cand
            v = u + width
            c = grid[v]
            if c == OPEN:
                grid[v] = mark_a
                dist[v] = nd
                append(v)
            elif c == mark_b:
                cand = nd + dist[v]
                if best < 0 or cand < best:
                    best = cand
        if best >= 0:
            return best
        front_a = nxt
        depth_a = nd
    return -1


def solve(data):
    """Return the output text for one input file's raw bytes."""
    answers = []
    for chunk in data.split(b"\n\n"):
        # The spec has no empty chunk; the cheap guard only keeps a
        # stray trailing blank line from becoming a phantom maze,
        # without copying a large chunk the way strip() would.
        if chunk and chunk != b"\n":
            answers.append(str(solve_maze(chunk)))
    return "\n".join(answers) + "\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(
        name for name in os.listdir(input_dir)
        if os.path.isfile(os.path.join(input_dir, name))
    )
    in_names = [name for name in names if name.endswith(".in")] or names
    name = in_names[0]
    stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "w",
              encoding="ascii", newline="\n") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
