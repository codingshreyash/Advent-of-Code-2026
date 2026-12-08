import sys
from fractions import Fraction


def parse(text: str) -> list[tuple[str, list[str]]]:
    rules = []
    for line in text.strip().splitlines():
        name, rest = line.split(" is ")
        rules.append((name, rest.split()))
    return rules


def locate(rules: list[tuple[str, list[str]]]) -> dict[str, tuple[int, int]]:
    known = {}
    changed = True
    while changed:
        changed = False
        for name, words in rules:
            if name in known:
                continue
            if words[0] == "at":
                x, y = words[1].split(",")
                known[name] = (int(x), int(y))
            elif words[0] == "between":
                a, b = words[1], words[3]
                if a not in known or b not in known:
                    continue
                known[name] = ((known[a][0] + known[b][0]) // 2, (known[a][1] + known[b][1]) // 2)
            else:
                other = words[2]
                if other not in known:
                    continue
                dx, dy = words[0].split(",")
                known[name] = (known[other][0] + int(dx), known[other][1] + int(dy))
            changed = True
    return known


def part1(text: str) -> str:
    x, y = locate(parse(text))["SHOVEL"]
    return f"{x},{y}"


def equations(rules: list[tuple[str, list[str]]]):
    # each one says: sum of coeff * location == (x, y)
    for name, words in rules:
        if words[0] == "at":
            x, y = words[1].split(",")
            yield {name: 1}, (int(x), int(y))
        elif words[0] == "between":
            yield {name: 2, words[1]: -1, words[3]: -1}, (0, 0)
        else:
            dx, dy = words[0].split(",")
            yield {name: 1, words[2]: -1}, (int(dx), int(dy))


def eliminate(rules: list[tuple[str, list[str]]]) -> dict[str, tuple[dict, Fraction, Fraction]]:
    # solved[a] = (terms, x, y) means a == (x, y) + sum of terms[b] * b
    solved = {}
    for coeffs, (x, y) in equations(rules):
        row = {}
        for name, c in coeffs.items():
            if name in solved:
                terms, sx, sy = solved[name]
                x -= c * sx
                y -= c * sy
                for other, k in terms.items():
                    row[other] = row.get(other, 0) + c * k
            else:
                row[name] = row.get(name, 0) + c
        row = {name: c for name, c in row.items() if c}
        if not row:
            continue

        pivot = next(iter(row))
        p = Fraction(row.pop(pivot))
        mine = {name: -c / p for name, c in row.items()}
        x, y = x / p, y / p
        for name, (terms, sx, sy) in solved.items():
            if pivot not in terms:
                continue
            c = terms.pop(pivot)
            for other, k in mine.items():
                terms[other] = terms.get(other, 0) + c * k
                if not terms[other]:
                    del terms[other]
            solved[name] = (terms, sx + c * x, sy + c * y)
        solved[pivot] = (mine, x, y)
    return solved


def part2(text: str) -> str:
    terms, x, y = eliminate(parse(text))["X"]
    assert not terms
    return f"{x},{y}"


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
    if "X is" in text:
        print(part2(text))
