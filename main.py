"""Fastest Python 3.13 maze shortest-path solver.

Reads every maze of one test from /input/<id>.in (or $MAKEFUN_INPUT_DIR)
and writes one answer line per maze to /output/<id>.out (or
$MAKEFUN_OUTPUT_DIR): the fewest 4-directional moves from S to E, or -1.

Method: a single breadth-first search from S over a flat grid padded with
a wall border, one level at a time, so the distance is the level counter
and no distance array is needed. The grid is built with C-level byte
joins, walls are pre-marked in the visited bytearray, and the hot loop
touches only that bytearray: one falsy test per neighbour. A maze with no
interior walls is answered directly by its Manhattan distance.
"""

import os

# '#' -> 1 (wall), every other byte -> 0 (open).
_TAB = bytes(1 if i == 35 else 0 for i in range(256))


def _solve(rows):
    r = len(rows)
    c = len(rows[0])
    w = c + 2
    # Padded grid: a wall border all round, built with C-level joins.
    grid = b"#" * w + b"#" + b"##".join(rows) + b"#" + b"#" * w
    s = grid.find(b"S")
    e = grid.find(b"E")
    seen = bytearray(grid.translate(_TAB))
    # No interior walls: the Manhattan distance is the answer.
    if seen.count(1) == 2 * w + 2 * r:
        sr, sc = divmod(s, w)
        er, ec = divmod(e, w)
        return abs(sr - er) + abs(sc - ec)
    seen[s] = 1
    q = [s]
    ap = q.append
    head = 0
    d = 0
    while head < len(q):
        d += 1
        end = len(q)
        while head < end:
            u = q[head]
            head += 1
            v = u - 1
            if not seen[v]:
                if v == e:
                    return d
                seen[v] = 1
                ap(v)
            v = u + 1
            if not seen[v]:
                if v == e:
                    return d
                seen[v] = 1
                ap(v)
            v = u - w
            if not seen[v]:
                if v == e:
                    return d
                seen[v] = 1
                ap(v)
            v = u + w
            if not seen[v]:
                if v == e:
                    return d
                seen[v] = 1
                ap(v)
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(in_dir))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    out = []
    for block in data.split(b"\n\n"):
        rows = block.split(b"\n")
        if rows and rows[-1] == b"":
            rows.pop()
        if not rows:
            continue
        out.append(str(_solve(rows)))
    if name.endswith(".in"):
        out_name = name[:-3] + ".out"
    else:
        out_name = name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
