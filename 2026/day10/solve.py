import heapq
import sys
from collections import deque
from itertools import combinations, product
from math import prod

MOVES = ((-1, 0), (1, 0), (0, -1), (0, 1))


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



class Room:
    """One robot's room, with its tiles numbered (the robot starts on tile 0)."""

    def __init__(self, region: list[str], start: tuple[int, int]):
        tiles = [start]
        number = {start: 0}
        for r, c in tiles:
            for dr, dc in MOVES:
                tile = (r + dr, c + dc)
                if region[tile[0]][tile[1]] != "#" and tile not in number:
                    number[tile] = len(tiles)
                    tiles.append(tile)
        self.size = len(tiles)
        self.shelters = {i for i, (r, c) in enumerate(tiles) if region[r][c] == "S"}
        # after[m][i] = tile the robot ends up on if it's on tile i and hears move m
        self.after = [
            [number.get((r + dr, c + dc), i) for i, (r, c) in enumerate(tiles)]
            for dr, dc in MOVES
        ]


def pair_distances(a: Room, b: Room) -> dict[tuple[int, int], int]:
    # fewest broadcasts to get just these two robots home, from every pair of tiles
    before = {}
    for state in product(range(a.size), range(b.size)):
        for m in range(4):
            new = (a.after[m][state[0]], b.after[m][state[1]])
            before.setdefault(new, []).append(state)
    dist = {state: 0 for state in product(a.shelters, b.shelters)}
    queue = deque(dist)
    while queue:
        state = queue.popleft()
        for prev in before.get(state, ()):
            if prev not in dist:
                dist[prev] = dist[state] + 1
                queue.append(prev)
    return dist


def fewest_broadcasts(region: list[str]) -> int:
    rooms = [
        Room(region, (r, c))
        for r, row in enumerate(region)
        for c, tile in enumerate(row)
        if tile == "@"
    ]
    # searching every robot at once is far too big, but any two robots on their
    # own are easy, and the whole group can't be faster than its slowest pair
    pairs = [
        (i, j, pair_distances(rooms[i], rooms[j]))
        for i, j in combinations(range(len(rooms)), 2)
    ]

    def at_least(state):
        return max(dist[state[i], state[j]] for i, j, dist in pairs)

    start = (0,) * len(rooms)
    best = {start: 0}
    heap = [(at_least(start), 0, start)]
    while heap:
        guess, steps, state = heapq.heappop(heap)
        if steps > best[state]:
            continue
        if guess == steps:
            return steps
        for m in range(4):
            new = tuple(room.after[m][i] for room, i in zip(rooms, state))
            if steps + 1 < best.get(new, steps + 2):
                best[new] = steps + 1
                heapq.heappush(heap, (steps + 1 + at_least(new), steps + 1, new))
    raise ValueError("no way to get every robot home")


def part2(text: str) -> int:
    return prod(fewest_broadcasts(region) for region in parse(text))


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
    print(part2(text))
