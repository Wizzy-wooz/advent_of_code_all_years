from collections import deque
from pathlib import Path
import re


def parse_buttons(data: str) -> list[str]:
    return re.findall(r"\[([^]]+)\]", data)


def press(value: int, button: str, *, max_display: int | None = None) -> int:
    if button == "oct":
        result = int(format(value, "o"))
    elif button == "bksp":
        result = value // 10
    elif "->" in button:
        old, new = button.split("->")
        result = int(str(value).replace(old, new))
    elif button.startswith("*"):
        result = value * int(button[1:])
    elif button.startswith("/"):
        result = value // int(button[1:])
    else:
        digit = int(button)
        result = value * 10 + digit if value else digit

    # In Part 2, a press producing more than four digits is a no-op.
    if max_display is not None and result > max_display:
        return value
    return result


def reachable(buttons: list[str], *, max_presses: int | None = None,
              max_display: int | None = None) -> set[int]:
    seen = {0}
    queue = deque([(0, 0)])

    while queue:
        value, presses = queue.popleft()
        if max_presses is not None and presses == max_presses:
            continue

        for button in buttons:
            result = press(value, button, max_display=max_display)
            if result not in seen:
                seen.add(result)
                queue.append((result, presses + 1))

    return seen


def solve(data: str) -> tuple[int, int]:
    buttons = parse_buttons(data)
    part1 = sum(reachable(buttons, max_presses=3))
    part2 = sum(reachable(buttons, max_display=9999))
    return part1, part2


def part1(data: str) -> int:
    return solve(data)[0]


def part2(data: str) -> int:
    return solve(data)[1]


if __name__ == "__main__":
    data = Path(__file__).with_name("input.txt").read_text()
    first, second = solve(data)
    print("Part 1:", first)
    print("Part 2:", second)
