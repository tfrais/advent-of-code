import sys
from collections import defaultdict
from pathlib import Path

# Keep direct script/debug launches able to import python/utils.py.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import run


def part1(lines: list[str]) -> int:
    m: defaultdict[int, list[int]] = defaultdict(list)

    for line in lines:
        left, right = line.split("-", 1)
        source = int(left)

        for raw_target in right.split(","):
            target = int(raw_target)
            m[source].append(target)
            m[target].append(source)

    while len(m) > 1:
        print(len(m))
        min_len = min(len(v) for v in m.values())
        min_keys = [k for k, v in m.items() if len(v) == min_len]
        for min_key in min_keys:
            del m[min_key]
            for k, v in m.items():
                if min_key in v:
                    v.remove(min_key)

    return list(m)[0]



def part2(lines: list[str]) -> int:
    return 0


if __name__ == "__main__":
    input_path = Path(__file__).parent / "inputs" / "day06_input.txt"
    run(part1, part2, input_path.read_text().splitlines())
