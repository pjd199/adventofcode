"""Advent of Code 2026.

Day 2: Fulminating Farmland

https://adventofcode.com/2026/day/2
"""
from collections import Counter

from adventus import Puzzle


def move(current: str, instructions: str):
    waypoints = {x: i for i, x in enumerate("roygbv")}
    distance = 0
    for instruction in instructions:
        if waypoints[current] < waypoints[instruction]:
            distance += waypoints[instruction] - waypoints[current]
        elif waypoints[current] == waypoints[instruction]:
            distance += len(waypoints)
        elif waypoints[current] > waypoints[instruction]:
            distance += len(waypoints) - \
                waypoints[current] + waypoints[instruction]
        current = instruction
    return distance, current


def solve() -> None:
    """Solve the puzzle."""
    # initiate the puzzle
    puzzle = Puzzle(2, 2026)
    data = puzzle.input

    # solve part one
    distance, _ = move("r", data)
    puzzle.submit_answer_one(distance)

    # solve part two
    possible = set(data)
    counter = Counter(data)

    current = "r"
    result = ""
    
    while possible:
        _, step = max(move(current, x) for x in possible)
        result += step * counter[step]
        current = step
        possible.remove(step)

    distance, _ = move("r", result)
    puzzle.submit_answer_two(distance)


if __name__ == "__main__":
    solve()
