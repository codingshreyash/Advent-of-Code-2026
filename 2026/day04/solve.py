import sys


def fits(barcode: str, size: int) -> bool:
    for start in range(size):
        colors = set(barcode[start::size]) - {"?"}
        if len(colors) > 1:
            return False
    return True


def shortest(barcode: str) -> int:
    size = 1
    while not fits(barcode, size):
        size += 1
    return size


def part1(text: str) -> int:
    return sum(shortest(barcode) for barcode in text.split())


def part2(text: str) -> int:
    return shortest("".join(text.split()))


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
    print(part2(text))
