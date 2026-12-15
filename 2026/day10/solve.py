import sys
from collections import deque
from math import prod


def parse(text: str) -> list[list[str]]:
    return [region.splitlines() for region in text.strip().split("\n\n")]


def steps_to_shelter(region: list[str], start: tuple[int, int]) -> int:
    seen = {start}
    queue = deque([(start, 0)])
    while queue:
        (r, c), steps = queue.popleft()
        if region[r][c] == "S":
            return steps
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if region[nr][nc] != "#" and (nr, nc) not in seen:
                seen.add((nr, nc))
                queue.append(((nr, nc), steps + 1))
    raise ValueError("robot can't reach a shelter")


def fewest(region: list[str]) -> int:
    # every robot is walled off in its own room with its own shelter
    return sum(
        steps_to_shelter(region, (r, c))
        for r, row in enumerate(region)
        for c, tile in enumerate(row)
        if tile == "@"
    )


def part1(text: str) -> int:
    return prod(fewest(region) for region in parse(text))


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
