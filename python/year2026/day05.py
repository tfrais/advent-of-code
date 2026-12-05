import re
import sys
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

# Keep direct script/debug launches able to import python/utils.py.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import run


_RE_ADD_DIGIT = re.compile(r"\[(\d)\]")
_RE_MULTIPLY = re.compile(r"\[\*(\d)\]")
_RE_DIVIDE = re.compile(r"\[\/(\d)\]")
_RE_REPLACE = re.compile(r"\[(\d)->(\d)\]")


@dataclass(frozen=True)
class Button:
    apply: Callable[[int], int]


def parse_button(button: str) -> Button:
    if button == "[oct]":
        return Button(lambda value: int(format(value, "o")))
    if button == "[bksp]":
        return Button(lambda value: value // 10)
    if m := _RE_ADD_DIGIT.fullmatch(button):
        digit = int(m[1])
        return Button(lambda value: value * 10 + digit)
    if m := _RE_MULTIPLY.fullmatch(button):
        digit = int(m[1])
        return Button(lambda value: value * digit)
    if m := _RE_DIVIDE.fullmatch(button):
        digit = int(m[1])
        return Button(lambda value: value // digit)
    if m := _RE_REPLACE.fullmatch(button):
        source, replacement = m.groups()
        return Button(lambda value: int(str(value).replace(source, replacement)))
    raise ValueError(f"could not parse button - {button}")


def part1(buttons: list[Button]) -> int:
    numbers: set[int] = {0}
    queue = deque([(0, 0)])

    while queue:
        value, presses = queue.popleft()

        if presses < 3:
            for button in buttons:
                new_value = button.apply(value)
                if new_value not in numbers:
                    numbers.add(new_value)
                    queue.append((new_value, presses + 1))

    return sum(numbers)


def part2(buttons: list[Button]) -> int:
    numbers: set[int] = {0}
    queue = deque([0])

    while queue:
        value = queue.popleft()

        for button in buttons:
            new_value = button.apply(value)
            if new_value < 10_000 and new_value not in numbers:
                numbers.add(new_value)
                queue.append(new_value)

    return sum(numbers)


if __name__ == "__main__":
    input_path = Path(__file__).parent / "inputs" / "day05_input.txt"
    buttons = [
        parse_button(token)
        for token in input_path.read_text().split()
    ]
    run(part1, part2, buttons)
