"""Advent of Code 2026.

Day 1: Dusty Shed

https://adventofcode.com/2026/day/1
"""

from collections import Counter
from math import prod

from adventus import Puzzle


def solve() -> None:
    """Solve the puzzle."""
    # initiate the puzzle
    puzzle = Puzzle(1, 2026)
    data = puzzle.input
    counter = Counter(int(x) for x in data.splitlines())
    items = sorted(counter, key=lambda x:(counter[x],x))

    # solve part one
    puzzle.submit_answer_one(prod(items[-3:]))
    puzzle.submit_answer_two(prod(items[:3]))

if __name__ == "__main__":
    solve()
