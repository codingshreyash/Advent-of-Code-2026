import sys

COLORS = "roygbv"


def part1(program: str) -> int:
    total, pos = 0, 0
    for ch in program.strip():
        target = COLORS.index(ch)
        total += (target - pos - 1) % len(COLORS) + 1
        pos = target
    return total


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        print(part1(f.read()))
