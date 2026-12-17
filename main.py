"""Fast maze shortest-path solver: BFS over a flat byte grid.

Reads the mazes in /input/<id>.in (blank-line separated, no count
line), writes one shortest-path length (or -1) per maze to
/output/<id>.out.
"""
import os
from collections import deque


def solve_maze(rows):
    """rows: list of bytes, each the same length. Returns steps S->E."""
    height = len(rows)
    width = len(rows[0])
    grid = b"".join(rows)
    start = grid.index(83)  # 'S'
    goal = grid.index(69)  # 'E'
    # Revised after timing the practice batch: array('i') keeps
    # the distance table compact on the largest mazes.
    from array import array

    dist = array("i", [-1]) * (height * width)
    dist[start] = 0
    queue = deque([start])
    while queue:
        i = queue.popleft()
        d = dist[i] + 1
        r, c = divmod(i, width)
        # Four neighbours, no wrap-around at the edges.
        if r > 0:
            j = i - width
            if dist[j] < 0 and grid[j] != 35:  # '#'
                if j == goal:
                    return d
                dist[j] = d
                queue.append(j)
        if r < height - 1:
            j = i + width
            if dist[j] < 0 and grid[j] != 35:
                if j == goal:
                    return d
                dist[j] = d
                queue.append(j)
        if c > 0:
            j = i - 1
            if dist[j] < 0 and grid[j] != 35:
                if j == goal:
                    return d
                dist[j] = d
                queue.append(j)
        if c < width - 1:
            j = i + 1
            if dist[j] < 0 and grid[j] != 35:
                if j == goal:
                    return d
                dist[j] = d
                queue.append(j)
    return -1


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    name = os.listdir(indir)[0]
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()
    answers = []
    for block in data.strip(b"\n").split(b"\n\n"):
        rows = block.split(b"\n")
        answers.append(str(solve_maze(rows)))
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    outpath = os.path.join(outdir, name.rsplit(".", 1)[0] + ".out")
    with open(outpath, "w") as f:
        f.write("\n".join(answers) + "\n")


main()
