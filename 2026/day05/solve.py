import sys


def press(button: str, value: int) -> int:
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return value // 10
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    return int(str(value) + button)


def part1(text: str) -> int:
    buttons = [b.strip("[]") for b in text.split()]
    seen = {0}
    current = {0}
    for _ in range(3):
        current = {press(b, v) for b in buttons for v in current}
        seen |= current
    return sum(seen)


def part2(text: str) -> int:
    buttons = [b.strip("[]") for b in text.split()]
    seen = {0}
    todo = [0]
    while todo:
        value = todo.pop()
        for b in buttons:
            result = press(b, value)
            if result <= 9999 and result not in seen:
                seen.add(result)
                todo.append(result)
    return sum(seen)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        text = f.read()
    print(part1(text))
    print(part2(text))
