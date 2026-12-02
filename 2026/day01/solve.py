import sys
from collections import Counter
from math import prod


def solve(text: str) -> tuple[int, int]:
    ranked = [id_ for id_, _ in Counter(map(int, text.split())).most_common()]
    return prod(ranked[:3]), prod(ranked[-3:])


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        part1, part2 = solve(f.read())
    print(part1)
    print(part2)
