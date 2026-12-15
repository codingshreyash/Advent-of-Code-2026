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



class Contradiction(Exception):
    pass


class Board:
    """Tracks which links between neighbouring tiles are on/off, and can undo."""

    def __init__(self, grid: list[list[str]]):
        self.grid = grid
        self.h, self.w = len(grid), len(grid[0])
        cells = [(r, c) for r in range(self.h) for c in range(self.w) if grid[r][c] != "#"]
        self.total = len(cells)
        self.links = []  # (cell a, cell b)
        self.link_id = {}
        self.around = {cell: [] for cell in cells}
        for r, c in cells:
            for nr, nc in ((r + 1, c), (r, c + 1)):
                if (nr, nc) in self.around:
                    self.link_id[(r, c), (nr, nc)] = len(self.links)
                    self.around[r, c].append(len(self.links))
                    self.around[nr, nc].append(len(self.links))
                    self.links.append(((r, c), (nr, nc)))
        self.state = [None] * len(self.links)
        self.used = {cell: 0 for cell in cells}
        # for the two ends of each unfinished piece of wire: the other end, and its length
        self.far = {cell: cell for cell in cells}
        self.size = {cell: 1 for cell in cells}
        self.undo = []

    def remember(self, table, key):
        self.undo.append((table, key, table[key]))

    def rollback(self, mark: int):
        while len(self.undo) > mark:
            table, key, old = self.undo.pop()
            table[key] = old

    def between(self, a, b):
        return self.link_id.get((a, b), self.link_id.get((b, a)))

    def assign(self, first: list[tuple[int, bool]]):
        todo = list(first)
        while todo:
            link, on = todo.pop()
            if self.state[link] is not None:
                if self.state[link] != on:
                    raise Contradiction
                continue
            self.remember(self.state, link)
            self.state[link] = on
            a, b = self.links[link]
            if on:
                if self.used[a] == 2 or self.used[b] == 2:
                    raise Contradiction
                for cell in (a, b):
                    self.remember(self.used, cell)
                    self.used[cell] += 1
                if self.far[a] == b:
                    # this closes a loop, which is only ok if it's the whole board
                    if self.size[a] != self.total:
                        raise Contradiction
                else:
                    end_a, end_b = self.far[a], self.far[b]
                    length = self.size[a] + self.size[b]
                    for end, other in ((end_a, end_b), (end_b, end_a)):
                        self.remember(self.far, end)
                        self.remember(self.size, end)
                        self.far[end] = other
                        self.size[end] = length
                    shortcut = self.between(end_a, end_b)
                    if shortcut not in (None, link) and length < self.total:
                        todo.append((shortcut, False))
            for cell in (a, b):
                unknown = [l for l in self.around[cell] if self.state[l] is None]
                if self.used[cell] + len(unknown) < 2:
                    raise Contradiction
                if self.used[cell] == 2:
                    todo.extend((l, False) for l in unknown)
                elif self.used[cell] + len(unknown) == 2:
                    todo.extend((l, True) for l in unknown)

    def works(self, link: int, on: bool) -> bool:
        mark = len(self.undo)
        try:
            self.assign([(link, on)])
            return True
        except Contradiction:
            return False
        finally:
            self.rollback(mark)

    def start(self):
        known = []
        for (r, c), links in self.around.items():
            if len(links) == 2:
                known.extend((l, True) for l in links)
            if self.grid[r][c] not in SHAPES:
                continue
            for (dr, dc), on in zip(SIDES, SHAPES[self.grid[r][c]]):
                link = self.between((r, c), (r + dr, c + dc))
                if link is not None:
                    known.append((link, on))
                elif on:
                    raise Contradiction
        self.assign(known)

    def solve(self) -> bool:
        # first rule out anything that immediately breaks, then guess
        progress = True
        while progress:
            progress = False
            for link in range(len(self.links)):
                if self.state[link] is not None:
                    continue
                if not self.works(link, True):
                    self.assign([(link, False)])
                    progress = True
                elif not self.works(link, False):
                    self.assign([(link, True)])
                    progress = True
        if None not in self.state:
            return True
        link = self.state.index(None)
        for on in (True, False):
            mark = len(self.undo)
            try:
                self.assign([(link, on)])
                if self.solve():
                    return True
            except Contradiction:
                pass
            self.rollback(mark)
        return False

    def shapes(self) -> list[list[str]]:
        by_sides = {v: k for k, v in SHAPES.items()}
        out = [row[:] for row in self.grid]
        for (r, c) in self.around:
            sides = []
            for dr, dc in SIDES:
                link = self.between((r, c), (r + dr, c + dc))
                sides.append(link is not None and self.state[link] is True)
            out[r][c] = by_sides[tuple(sides)]
        return out


def part2(text: str) -> int:
    board = Board(parse(text))
    board.start()
    assert board.solve()
    return print_time(board.shapes())


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
    print(part2(text))
