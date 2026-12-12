import sys
from pathlib import Path

# Keep direct script/debug launches able to import python/utils.py.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import run


TILES = {
    "|": {(0, -1), (0, 1)},
    "-": {(-1, 0), (1, 0)},
    "F": {(0, 1), (1, 0)},
    "7": {(0, 1), (-1, 0)},
    "L": {(0, -1), (1, 0)},
    "J": {(0, -1), (-1, 0)}
}


PRINT_COST = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}


def inverted_vector(vector: tuple[int, int]) -> tuple[int, int]:
    x, y = vector
    return (-x, -y)


def traces_print_time(lines: list[str]) -> int:
    cost = 0
    for y, line in enumerate(lines):
        for x, tile in enumerate(line):
            cost += PRINT_COST.get(tile, 0) * (1 + y + 1000 * x)
    return cost


def part1(lines: list[str]) -> int:
    changed = True
    x_range = range(0, len(lines[0].strip()))
    y_range = range(0, len(lines))
    while changed:
        changed = False
        for y, line in enumerate(lines):
            for x, tile in enumerate(line):
                if tile == ".":
                    open_connections = set()
                    adjanced_traces = set()
                    for v in {(0, -1), (0, 1), (-1, 0), (1, 0)}:
                        n_x = x + v[0]
                        n_y = y + v[1]
                        if n_x in x_range and n_y in y_range:
                            n_tile = lines[n_y][n_x]
                            if n_tile == ".":
                                open_connections.add(v)
                            if inverted_vector(v) in TILES.get(n_tile, set()):
                                open_connections.add(v)
                                adjanced_traces.add(v)
                    if len(open_connections) == 2:
                        for k, v in TILES.items():
                            if v == open_connections:
                                lines[y] = lines[y][:x] + k + lines[y][x + 1:]
                                changed = True
                    if len(adjanced_traces) == 2:
                        for k, v in TILES.items():
                            if v == adjanced_traces:
                                lines[y] = lines[y][:x] + k + lines[y][x + 1:]
                                changed = True

    # print("\n".join(lines))
    return traces_print_time(lines)


def part2(lines: list[str]) -> int:
    return -1


if __name__ == "__main__":
    input_path = Path(__file__).parent / "inputs" / "day09_input.txt"
    lines = input_path.read_text().splitlines()
    run(part1, part2, lines.copy())
