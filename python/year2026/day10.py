import sys
from itertools import groupby
from pathlib import Path
from math import prod
from dataclasses import dataclass
from collections import deque

# Keep direct script/debug launches able to import python/utils.py.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import run

@dataclass(frozen=True, slots=True)
class Point:
    x: int
    y: int


def adjacent_points(p: Point) -> list[Point]:
    return [
        Point(p.x - 1, p.y),
        Point(p.x + 1, p.y),
        Point(p.x, p.y - 1),
        Point(p.x, p.y + 1)
    ]


def find_robots(lines: list[str]) -> list[Point]:
    found: list[Point] = []
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == "@":
                found.append(Point(x, y))
    return found


def part1_solve_robot(lines: list[str], initial_position: Point) -> int:
    paths = deque([[initial_position]])
    while paths:
        current_path = paths.pop()
        current_point = current_path[-1]

        if lines[current_point.y][current_point.x] == "S":
            return len(current_path)

        for adjacent in adjacent_points(current_point):
            if lines[adjacent.y][adjacent.x] == "S":
                return len(current_path)
            if lines[adjacent.y][adjacent.x] == "." and adjacent not in current_path:
                paths.append(current_path + [adjacent])

    raise ValueError("solution not found")


def part1_solve_region(lines: list[str]) -> int:
    return sum(part1_solve_robot(lines, robot) for robot in find_robots(lines))


def part1(lines: list[str]) -> int:
    return prod(
        part1_solve_region(list(group))
        for is_blank, group in groupby(lines, key=lambda line: not line.strip())
        if not is_blank
    )


def part2(lines: list[str]) -> int:
    return -1


if __name__ == "__main__":
    input_path = Path(__file__).parent / "inputs" / "day10_input.txt"
    lines = input_path.read_text().splitlines()
    run(part1, part2, lines)
