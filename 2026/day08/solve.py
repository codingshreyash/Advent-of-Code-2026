import sys


def parse(text: str) -> tuple[str, int, int]:
    seed, start, length = [line.split(": ")[1] for line in text.strip().splitlines()]
    return seed, int(start), int(length)


def part1(text: str) -> str:
    seed, start, length = parse(text)
    s = seed
    n = 1
    while len(s) < start + length - 1:
        s += s[n - 1 : 2 * n - 1][::-1]
        n += 1
    return s[start - 1 : start - 1 + length]


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
