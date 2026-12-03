import sys


def part1(text: str) -> int:
    grid = text.split()
    trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}
    total = 0
    for r, c in trees:
        for d in range(1, len(grid)):
            if (r, c + d) in trees and (r + d, c) in trees and (r + d, c + d) in trees:
                total += 1
    return total


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
