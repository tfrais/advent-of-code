import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Dict


_RE_EXACT_LOCATION = re.compile(r"(\w+) is at (\d+),(\d+)")
_RE_DIFF_LOCATION = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
_RE_BETWEEN_LOCATION = re.compile(r"(\w+) is between (\w+) and (\w+)")


@dataclass(frozen=True, slots=True)
class Point:
    x: int
    y: int


def compute(instructions_list: list[str], target_node: str) -> Point:
    points_map: Dict[str, Point] = {}
    changed = True

    while changed:
        if target_node in points_map:
            return points_map[target_node]

        print(len(points_map))

        changed = False
        for instruction in instructions_list:
            if m := _RE_EXACT_LOCATION.fullmatch(instruction):
                if m[1] not in points_map:
                    points_map[m[1]] = Point(int(m[2]), int(m[3]))
                    changed = True

            if m := _RE_DIFF_LOCATION.fullmatch(instruction):
                source = m[1]
                diff_x = int(m[2])
                diff_y = int(m[3])
                target = m[4]

                if source in points_map and target not in points_map:
                    source_val = points_map[source]
                    points_map[target] = Point(
                        source_val.x - diff_x, source_val.y - diff_y)
                    changed = True
                if source not in points_map and target in points_map:
                    target_val = points_map[target]
                    points_map[source] = Point(
                        target_val.x + diff_x, target_val.y + diff_y)
                    changed = True

            if m := _RE_BETWEEN_LOCATION.fullmatch(instruction):
                nodeA = m[1]
                nodeB = m[2]
                nodeC = m[3]

                if nodeA not in points_map and nodeB in points_map and nodeC in points_map:
                    valB = points_map[nodeB]
                    valC = points_map[nodeC]
                    points_map[nodeA] = Point(
                        (valB.x + valC.x) // 2, (valB.y + valC.y) // 2)
                    changed = True

                if nodeB not in points_map and nodeA in points_map and nodeC in points_map:
                    valA = points_map[nodeA]
                    valC = points_map[nodeC]
                    points_map[nodeB] = Point(
                        2 * valA.x - valC.x, 2 * valA.y - valC.y)
                    changed = True

                if nodeC not in points_map and nodeA in points_map and nodeB in points_map:
                    valA = points_map[nodeA]
                    valB = points_map[nodeB]
                    points_map[nodeC] = Point(
                        2 * valA.x - valB.x, 2 * valA.y - valB.y)
                    changed = True

    raise ValueError("solution not found")


if __name__ == "__main__":
    input_path = Path(__file__).parent / "inputs" / "day07_input.txt"
    print(f"Part 1 - {compute(input_path.read_text().splitlines(), "SHOVEL")}")
    print(f"Part 2 - {compute(input_path.read_text().splitlines(), "X")}")
