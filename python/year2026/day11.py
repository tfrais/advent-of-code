import re
import sys
from pathlib import Path

# Keep direct script/debug launches able to import python/utils.py.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import run


_RE_ROOT = re.compile(r"acc = (.*?)( if .*)?")
_RE_CONDITION = re.compile(r" if acc ([><]) ([-]?\d+)")
_RE_INSTRUCTION_ADD = re.compile(r"acc \+ ([-]?\d+)")
_RE_INSTRUCTION_SUBTRACT = re.compile(r"([-]?\d+) \- acc")

def apply(acc: int, instruction: str) -> int:
    if m_root := _RE_ROOT.fullmatch(instruction):

        # condition
        optional_condition_match = m_root[2]
        if optional_condition_match:
            if m_cond := _RE_CONDITION.fullmatch(optional_condition_match):
                condition_comparison_value = int(m_cond[2])
                if m_cond[1] == '<':
                    condition = acc < condition_comparison_value
                else:
                    condition = acc > condition_comparison_value
                if not condition:
                    return acc  # the condition evaluated as false, skipping this instruction
            else:
                raise ValueError(
                    f"could not parse instruction condition - {instruction}")

        # instruction
        instruction_match = m_root[1]
        if m_add := _RE_INSTRUCTION_ADD.fullmatch(instruction_match):
            return acc + int(m_add[1])
        if m_subtract := _RE_INSTRUCTION_SUBTRACT.fullmatch(instruction_match):
            return int(m_subtract[1]) - acc
        raise ValueError(f"could not parse instruction - {instruction}")
    else:
        raise ValueError(f"could not parse instruction root - {instruction}")


def part1(instructions: list[str]) -> int:
    acc = 2026
    for instruction in instructions:
        acc = apply(acc, instruction)
    return acc


def part2(instructions: list[str]) -> int:
    return -1


if __name__ == "__main__":
    input_path = Path(__file__).parent / "inputs" / "day11_input.txt"
    lines = input_path.read_text().splitlines()
    run(part1, part2, lines)
