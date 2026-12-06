import sys
from collections import defaultdict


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


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
