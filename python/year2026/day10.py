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


def distances_to_exit(lines: list[str]) -> dict[Point, int]:
    dist: dict[Point, int] = {}
    queue: deque[Point] = deque()
    for y, row in enumerate(lines):
        for x, c in enumerate(row):
            if c == "S":
                dist[Point(x, y)] = 0
                queue.append(Point(x, y))
    while queue:
        p = queue.popleft()
        for n in adjacent_points(p):
            if n not in dist and lines[n.y][n.x] in [".", "@", "S"]:
                dist[n] = dist[p] + 1
                queue.append(n)
    return dist


def max_distances_to_exit(distance_to_exit_dict: dict[Point, int], positions) -> int:
    return max(distance_to_exit_dict[position] for position in positions)


def part2_solve_region(lines: list[str]) -> int:
    distance_to_exit_dict = distances_to_exit(lines)
    initial_positions = tuple(find_robots(lines))
    # (positions of robots, how many steps they took, sum of distances)
    states = deque([(initial_positions, 0, max_distances_to_exit(
        distance_to_exit_dict, initial_positions))])
    seen = {initial_positions}

    while states:
        current_positions, current_steps, current_max_distance = states.popleft()

        for v in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_positions: list[Point] = []
            for current_position in current_positions:
                new_position = Point(current_position.x +
                                     v[1], current_position.y + v[0])
                if lines[new_position.y][new_position.x] in [".", "S", "@"]:
                    new_positions.append(new_position)
                else:
                    new_positions.append(current_position)
            next_positions = tuple(new_positions)
            if next_positions != current_positions and next_positions not in seen:
                if all(lines[next_position.y][next_position.x] == "S" for next_position in next_positions):
                    print(current_steps + 1)
                    return current_steps + 1

                # pruning by distance
                next_position_max_distance = max_distances_to_exit(
                    distance_to_exit_dict, next_positions)
                if (next_position_max_distance + current_steps < 600):
                    seen.add(next_positions)
                    states.append(
                        (next_positions, current_steps + 1, next_position_max_distance))

    raise ValueError("solution not found")


def part2(lines: list[str]) -> int:
    return prod(
        part2_solve_region(list(group))
        for is_blank, group in groupby(lines, key=lambda line: not line.strip())
        if not is_blank
    )


if __name__ == "__main__":
    input_path = Path(__file__).parent / "inputs" / "day10_input.txt"
    lines = input_path.read_text().splitlines()
    run(part1, part2, lines)
