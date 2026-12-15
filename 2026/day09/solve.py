import sys

# which sides each shape connects on: (up, down, left, right)
SHAPES = {
    "|": (True, True, False, False),
    "-": (False, False, True, True),
    "F": (False, True, False, True),
    "7": (False, True, True, False),
    "L": (True, False, False, True),
    "J": (True, False, True, False),
}
TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
SIDES = [(-1, 0), (1, 0), (0, -1), (0, 1)]
OPPOSITE = [1, 0, 3, 2]


def parse(text: str) -> list[list[str]]:
    return [list(line) for line in text.strip().splitlines()]


def deduce(grid: list[list[str]]) -> list[list[str]]:
    h, w = len(grid), len(grid[0])
    # sides[r][c][d] is True/False once we know whether the tile connects that way
    sides = [[[None] * 4 for _ in range(w)] for _ in range(h)]
    todo = []

    def mark(r, c, d, value):
        if sides[r][c][d] is not None:
            return
        sides[r][c][d] = value
        todo.append((r, c))
        dr, dc = SIDES[d]
        nr, nc = r + dr, c + dc
        if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != "#":
            if sides[nr][nc][OPPOSITE[d]] is None:
                sides[nr][nc][OPPOSITE[d]] = value
                todo.append((nr, nc))

    for r in range(h):
        for c in range(w):
            if grid[r][c] == "#":
                continue
            for d, (dr, dc) in enumerate(SIDES):
                nr, nc = r + dr, c + dc
                if not (0 <= nr < h and 0 <= nc < w) or grid[nr][nc] == "#":
                    mark(r, c, d, False)
            if grid[r][c] in SHAPES:
                for d, value in enumerate(SHAPES[grid[r][c]]):
                    mark(r, c, d, value)

    while todo:
        r, c = todo.pop()
        mine = sides[r][c]
        if mine.count(True) == 2:
            for d in range(4):
                mark(r, c, d, False)
        elif mine.count(False) == 2:
            for d in range(4):
                mark(r, c, d, True)

    by_sides = {v: k for k, v in SHAPES.items()}
    out = [row[:] for row in grid]
    for r in range(h):
        for c in range(w):
            if grid[r][c] == ".":
                out[r][c] = by_sides.get(tuple(sides[r][c]), ".")
    return out


def print_time(grid: list[list[str]]) -> int:
    total = 0
    for r, row in enumerate(grid):
        for c, tile in enumerate(row):
            if tile in TIMES:
                total += TIMES[tile] * (1 + r + 1000 * c)
    return total


def part1(text: str) -> int:
    return print_time(deduce(parse(text)))


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
