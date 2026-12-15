import sys


def parse(text: str) -> list[tuple[str, int, str | None, int]]:
    program = []
    for line in text.strip().splitlines():
        words = line.split()
        if words[2] == "acc":
            op, x = "add", int(words[4])
        else:
            op, x = "flip", int(words[2])
        if "if" in words:
            program.append((op, x, words[-2], int(words[-1])))
        else:
            program.append((op, x, None, 0))
    return program


def run(program: list[tuple[str, int, str | None, int]], acc: int) -> int:
    for op, x, compare, y in program:
        if compare == "<" and not acc < y:
            continue
        if compare == ">" and not acc > y:
            continue
        acc = acc + x if op == "add" else x - acc
    return acc


def part1(text: str) -> int:
    return run(parse(text), 2026)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
