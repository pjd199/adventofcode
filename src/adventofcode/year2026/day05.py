"""Advent of Code 2026.

Day 5: Rhythmic Factory

https://adventofcode.com/2026/day/5
"""

from collections import deque
from functools import cache
from itertools import product

from adventus import Puzzle


@cache
def press(buttons):
    if len(buttons) <= 1:
        value = "0"
    else:
        value = press(buttons[:-1])

    b = buttons[-1]
    match b[1]:
        case "o":
            value = f"{int(value):o}"
        case "*":
            value = str(int(value) * int(b[2]))
        case "/":
            value = str(int(value) // int(b[2]))
        case "b":
            value = value[:-1] if len(value) > 1 else "0"
        case _ if b[2] == "-":
            value = value.replace(b[1], b[4])
        case _ if b[1].isnumeric():
            value = b[1] if value == "0" else value + b[1]
        case _:
            print("error", b)
    return value


def solve() -> None:
    """Solve the puzzle."""
    # initiate the puzzle
    puzzle = Puzzle(5, 2026)
    data = puzzle.input

    # data = "[9] [*9] [/2] [1->9] [oct] [bksp]"

    buttons = data.split()

    # solve part one
    result = sum({
        int(press(tuple(b)))
        for length in range(1, 4)
        for b in product(buttons, repeat=length)
    })
    puzzle.submit_answer_one(result)

    # solve part two
    found = set()
    queue = deque([()])

    while queue:
        seq = queue.pop()
        for button in buttons:
            display = press(seq + (button,))
            if len(display) <= 4 and int(display) not in found:
               found.add(int(display))
               queue.appendleft(seq + (button,)) 

    puzzle.submit_answer_two(sum(found))

if __name__ == "__main__":
    solve()
