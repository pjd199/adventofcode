"""Advent of Code 2026.

Day 3: Foggy Forest

https://adventofcode.com/2026/day/3
"""

from adventus import Puzzle

from itertools import combinations


def solve() -> None:
    """Solve the puzzle."""
    # initiate the puzzle
    puzzle = Puzzle(3, 2026)
    data = puzzle.input

    grid = {
        (x, y)
        for y, row in enumerate(data.splitlines())
        for x, value in enumerate(row)
        if value == "#"
    }

    max_x, max_y = map(max, zip(*grid))

    rows = {i: set() for i in range(max_x+1)}
    cols = {i: set() for i in range(max_y+1)}

    for x, y in grid:
        rows[y].add(x)
        cols[x].add(y)

    # solve part one
    result = 0
    for x, y in grid:
        possible = {i-x for i in rows[y] if i > x}
        for a in possible:
            if (x, y) in grid and (x+a, y) in grid and (x, y+a) in grid and (x+a, y+a) in grid:
                result += 1

    puzzle.submit_answer_one(result)

    # solve part two
    found = set()
    for (x1, y1), (x2, y2) in combinations(grid, 2):
        dx = x2-x1
        dy = y2-y1
        (x3, y3) = (x2-dy, y2+dx)
        (x4, y4) = (x3-dx, y3-dy)

        square = frozenset(
            {(x1, y1), (x2, y2), (x3, y3), (x4, y4)})
        if square <= grid:
            found.add(square)

    puzzle.submit_answer_two(len(found))


if __name__ == "__main__":
    solve()
