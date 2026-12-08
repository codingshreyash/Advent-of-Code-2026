import sys
from math import isqrt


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


def letter(seed: str, pos: int) -> str:
    # walk back through the copies until we land inside the seed
    while pos > len(seed):
        rest = pos - len(seed)
        n = (isqrt(8 * rest) + 1) // 2
        while n * (n + 1) // 2 < rest:
            n += 1
        while n * (n - 1) // 2 >= rest:
            n -= 1
        k = rest - n * (n - 1) // 2
        pos = 2 * n - k
    return seed[pos - 1]


def part2(text: str) -> str:
    seed, start, length = parse(text)
    start += 100000000000000
    return "".join(letter(seed, start + i) for i in range(length))


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
    print(part2(text))
