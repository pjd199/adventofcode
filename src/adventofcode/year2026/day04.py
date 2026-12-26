"""Advent of Code 2026.

Day 4: Perilous Pier

https://adventofcode.com/2026/day/4
"""

from adventus import Puzzle

from itertools import cycle, permutations


def validate(barcode, instruction):
    return all(
        x == y or x == "?"
        for x, y in zip(barcode, cycle(instruction))
    )

def check(barcode, instruction_length):
    for position in range(instruction_length):
        # check all steps in this have the same character or ?
        items = {barcode[i] for i in range(
            position, len(barcode), instruction_length)}
        if len(items - {"?"}) > 1:
            return False
    return True


def solve() -> None:
    """Solve the puzzle."""
    # initiate the puzzle
    puzzle = Puzzle(4, 2026)
    data = puzzle.input

    result = sum(
        len(next(
            instruction
            for instruction_length in range(1, len(barcode)+1)
            for instruction in permutations(barcode, instruction_length)
            if validate(barcode, instruction)
        ))
        for barcode in data.splitlines()
    )
    puzzle.submit_answer_one(result)

    # solve part two
    barcode = "".join(data.splitlines())

    result = next(
        i
        for i in range(1, len(barcode))
        if check(barcode, i)
    )
    puzzle.submit_answer_two(result)


if __name__ == "__main__":
    solve()
