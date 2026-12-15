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



def undo(op: str, x: int, lo: int, hi: int) -> tuple[int, int]:
    # the range of values that the instruction turns into lo..hi
    if op == "add":
        return lo - x, hi - x
    return x - hi, x - lo


def tidy(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    merged = []
    for lo, hi in sorted(ranges):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(hi, merged[-1][1]))
        else:
            merged.append((lo, hi))
    return merged


def inputs_for(program: list[tuple[str, int, str | None, int]], target: int) -> list[tuple[int, int]]:
    # run the program backwards, tracking every value that still ends at target
    ranges = [(target, target)]
    for op, x, compare, y in reversed(program):
        before = []
        for lo, hi in ranges:
            ran_lo, ran_hi = undo(op, x, lo, hi)
            if compare == "<":
                # ran if acc < y, otherwise left alone
                ran_hi = min(ran_hi, y - 1)
                lo = max(lo, y)
            elif compare == ">":
                ran_lo = max(ran_lo, y + 1)
                hi = min(hi, y)
            if ran_lo <= ran_hi:
                before.append((ran_lo, ran_hi))
            if compare and lo <= hi:
                before.append((lo, hi))
        ranges = tidy(before)
    return ranges


def part2(text: str) -> int:
    return sum(hi - lo + 1 for lo, hi in inputs_for(parse(text), 2026))


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
    print(part2(text))
