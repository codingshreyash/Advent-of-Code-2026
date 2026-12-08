import sys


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


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
