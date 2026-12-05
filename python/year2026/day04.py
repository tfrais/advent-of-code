from pathlib import Path


def minimal_instruction_length(barcode):
    n = len(barcode)
    for length in range(1, n):
        if all(len(set(barcode[i::length]) - {'?'}) <= 1 for i in range(length)):
            return length
    return n


if __name__ == "__main__":
    lines = Path("inputs/day04_input.txt").read_text().splitlines()

    print(f"Part 1 - {sum(minimal_instruction_length(line) for line in lines)}")
    print(f"Part 2 - {minimal_instruction_length("".join(lines))}")