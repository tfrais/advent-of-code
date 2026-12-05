import sys
from pathlib import Path

# Keep direct script/debug launches able to import python/utils.py.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import run


def minimal_instruction_length(barcode: str) -> int:
    n = len(barcode)
    for length in range(1, n):
        if all(len(set(barcode[i::length]) - {'?'}) <= 1 for i in range(length)):
            return length
    return n


def part1(lines: list[str]) -> int:
    return sum(minimal_instruction_length(line) for line in lines)


def part2(lines: list[str]) -> int:
    return minimal_instruction_length("".join(lines))


if __name__ == "__main__":
    input_path = Path(__file__).parent / "inputs" / "day04_input.txt"
    lines = input_path.read_text().splitlines()
    run(part1, part2, lines)