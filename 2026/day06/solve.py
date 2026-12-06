import sys
from collections import defaultdict

PLACES = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

TURNS = [
    lambda x, y: (x, y),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (-x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, x),
    lambda x, y: (y, -x),
    lambda x, y: (-y, -x),
]


def parse(text: str) -> dict[str, set[str]]:
    wires = defaultdict(set)
    for line in text.split():
        light, others = line.split("-")
        for other in others.split(","):
            wires[light].add(other)
            wires[other].add(light)
    return wires


def distances(wires: dict[str, set[str]], start: str) -> dict[str, int]:
    dist = {start: 0}
    todo = [start]
    for light in todo:
        for other in wires[light]:
            if other not in dist:
                dist[other] = dist[light] + 1
                todo.append(other)
    return dist


def part1(text: str) -> str:
    wires = parse(text)
    corners = [light for light in wires if len(wires[light]) == 2]
    from_corners = [distances(wires, corner) for corner in corners]
    return min(wires, key=lambda light: max(dist[light] for dist in from_corners))


def layout(wires: dict[str, set[str]]) -> dict[str, tuple[int, int]]:
    corners = [light for light in wires if len(wires[light]) == 2]
    from_a = distances(wires, corners[0])
    side = max(from_a.values()) // 2
    b = next(corner for corner in corners if from_a[corner] == side)
    from_b = distances(wires, b)
    grid = {}
    for light in wires:
        x = (from_a[light] - from_b[light] + side) // 2
        y = (from_a[light] + from_b[light] - side) // 2
        grid[light] = (x, y)
    return grid


def part2(text: str, places: dict[str, tuple[int, int]] = PLACES, target: str = "2026") -> str:
    grid = layout(parse(text))
    first = next(iter(places))
    for turn in TURNS:
        turned = {light: turn(x, y) for light, (x, y) in grid.items()}
        dx = places[first][0] - turned[first][0]
        dy = places[first][1] - turned[first][1]
        moved = {light: (x + dx, y + dy) for light, (x, y) in turned.items()}
        if all(moved[light] == place for light, place in places.items()):
            x, y = moved[target]
            return f"{x},{y}"


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
    print(part2(text))
