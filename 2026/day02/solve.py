import sys
from collections import Counter

COLORS = "roygbv"
N = len(COLORS)


def distance(pos: int, target: int) -> int:
    return (target - pos - 1) % N + 1


def part1(program: str) -> int:
    total, pos = 0, 0
    for ch in program.strip():
        target = COLORS.index(ch)
        total += distance(pos, target)
        pos = target
    return total


def part2(program: str) -> int:
    counts = Counter(COLORS.index(ch) for ch in program.strip())
    total, pos = 0, 0
    while counts:
        target = max(counts, key=lambda c: distance(pos, c))
        total += distance(pos, target)
        counts[target] -= 1
        if not counts[target]:
            del counts[target]
        pos = target
    return total


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        program = f.read()
    print(part1(program))
    print(part2(program))
