import heapq
import sys
from collections import deque

# sides of a room, and the step that leaves through each one
UP, DOWN, LEFT, RIGHT = range(4)
STEP = {UP: (-1, 0), DOWN: (1, 0), LEFT: (0, -1), RIGHT: (0, 1)}
OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}
EXPANSIONS = 8


def parse(text: str) -> dict[str, tuple[list[str], list[str]]]:
    rooms = {}
    blocks = text.strip().split("\n\n")
    for i in range(0, len(blocks), 3):
        name = blocks[i].strip().split('"')[1]
        rooms[name] = (blocks[i + 1].split(), blocks[i + 2].split())
    return rooms


def doorways(size: int) -> dict[int, tuple[int, int]]:
    # every room's four doorways are in the middle of its walls
    mid = size // 2
    return {UP: (0, mid), DOWN: (size - 1, mid), LEFT: (mid, 0), RIGHT: (mid, size - 1)}


def mundane_distances(shape: list[str]) -> dict[int, dict[int, int]]:
    # steps between each pair of doorways of a plain room (missing = no way through)
    size = len(shape)
    doors = doorways(size)
    result = {}
    for side, start in doors.items():
        dist = {start: 0}
        queue = deque([start])
        while queue:
            r, c = queue.popleft()
            for dr, dc in STEP.values():
                nr, nc = r + dr, c + dc
                if 0 <= nr < size and 0 <= nc < size and shape[nr][nc] == "." and (nr, nc) not in dist:
                    dist[nr, nc] = dist[r, c] + 1
                    queue.append((nr, nc))
        result[side] = {other: dist[door] for other, door in doors.items() if door in dist}
    return result


def recursive_distances(layout: list[str], inner: dict[str, dict[int, dict[int, int]]]) -> dict[int, dict[int, int]]:
    # same thing for a room made of smaller rooms, whose doorway distances we already know.
    # only the middle room on each wall actually leads anywhere, so the big room
    # ends up with four doorways just like a plain one.
    size = len(layout)
    doors = doorways(size)
    result = {}
    for side, (r, c) in doors.items():
        start = (r, c, side)
        dist = {start: 0}
        heap = [(0, start)]
        while heap:
            d, (r, c, at) = heapq.heappop(heap)
            if d > dist[r, c, at]:
                continue
            # walk through this room to another of its doorways...
            options = [(d + steps, (r, c, other)) for other, steps in inner[layout[r][c]][at].items()]
            # ...or step through the doorway into the room next door
            nr, nc = r + STEP[at][0], c + STEP[at][1]
            if 0 <= nr < size and 0 <= nc < size:
                options.append((d + 1, (nr, nc, OPPOSITE[at])))
            for nd, node in options:
                if nd < dist.get(node, nd + 1):
                    dist[node] = nd
                    heapq.heappush(heap, (nd, node))
        result[side] = {
            other: dist[r, c, other] for other, (r, c) in doors.items() if (r, c, other) in dist
        }
    return result


def part1(text: str, expansions: int = EXPANSIONS) -> int:
    rooms = parse(text)
    distances = {name: mundane_distances(shape) for name, (_, shape) in rooms.items()}
    for _ in range(expansions + 1):
        distances = {name: recursive_distances(layout, distances) for name, (layout, _) in rooms.items()}
    return distances["T"][LEFT][RIGHT]


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
