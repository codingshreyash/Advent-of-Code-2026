import sys


def parse(text: str) -> set[tuple[int, int]]:
    grid = text.split()
    return {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}


def part1(text: str) -> int:
    trees = parse(text)
    size = len(text.split())
    total = 0
    for r, c in trees:
        for d in range(1, size):
            if (r, c + d) in trees and (r + d, c) in trees and (r + d, c + d) in trees:
                total += 1
    return total


def part2(text: str) -> int:
    trees = parse(text)
    total = 0
    for r1, c1 in trees:
        for r2, c2 in trees:
            dr, dc = r2 - r1, c2 - c1
            if dr >= 0 and dc > 0:
                if (r1 + dc, c1 - dr) in trees and (r2 + dc, c2 - dr) in trees:
                    total += 1
    return total


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
    print(part2(text))
