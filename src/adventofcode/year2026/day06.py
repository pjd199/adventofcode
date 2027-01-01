"""Advent of Code 2026.

Day 6: Obscured Airfield

https://adventofcode.com/2026/day/6
"""

from adventus import Puzzle


def orientation(x: int, y: int, orientation: int) -> tuple[int, int]:
    """Apply one of the 8 dihedral (D4) symmetries to (x, y)."""
    match orientation:
        case 0:
            return (x, y)        # Identity (0°)
        case 1:
            return (-y, x)       # Rotate 90° counter-clockwise
        case 2:
            return (-x, -y)      # Rotate 180°
        case 3:
            # Rotate 270° counter-clockwise (90° clockwise)
            return (y, -x)
        case 4:
            return (-x, y)       # Mirror horizontally (flip across y-axis)
        case 5:
            return (x, -y)       # Mirror vertically (flip across x-axis)
        case 6:
            return (y, x)        # Reflect across main diagonal (y = x)
        case 7:
            return (-y, -x)      # Reflect across anti-diagonal (y = -x)
        case _:
            raise ValueError(
                f"orientation must be between 1 and 8, got {orientation}")


def solve() -> None:
    """Solve the puzzle."""
    # initiate the puzzle
    puzzle = Puzzle(6, 2026)
    data = puzzle.input

    # parse input data
    connections = {
        int(line.split("-")[0]): set(
            map(int, line.split("-")[1].split(","))
        )
        for line in data.splitlines()
    }
    # then add the two way links
    for light in list(connections.keys()):
        for x in connections[light]:
            connections.setdefault(x, set()).add(light)

    # solve part one

    # sort the pieces into type
    corner, edge, middle = (
        {light for light, x in connections.items() if len(x) == length}
        for length in range(2, 5)
    )

    # position the corners and edges
    grid = {}
    x, y = (0, 0)
    delta = ((1, 0), (0, 1), (-1, 0), (0, -1))
    delta_i = 0
    grid[(x, y)] = corner.pop()
    while corner or edge:
        current_id = grid[(x, y)]
        current_connections = connections[current_id]
        next_is_corner = current_connections & corner
        if next_is_corner:
            x, y = x + delta[delta_i][0], y + delta[delta_i][1]
            delta_i = (delta_i + 1) % 4
            grid[(x, y)] = next_is_corner.pop()
            corner.remove(grid[(x, y)])
        else:
            next_is_edge = current_connections & edge
            x, y = x+delta[delta_i][0], y+delta[delta_i][1]
            grid[(x, y)] = next_is_edge.pop()
            edge.remove(grid[(x, y)])

    # position the middle pieces
    max_x, max_y = ((max(a)) for a in zip(*grid.keys()))
    for y in range(1, max_y):
        for x in range(1, max_x):
            above = connections[grid[(x, y-1)]]
            left = connections[grid[(x-1, y)]]
            grid[(x, y)] = (above & left & middle).pop()
            middle.remove(grid[(x, y)])

    # find the light at the centre
    result = grid[(max_x//2, max_y//2)]
    puzzle.submit_answer_one(result)

    # solve part two
    positions = {v: k for k, v in sorted(grid.items())}
    fixed_points = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    target_light = 2026

    for i in range(8):
        x1, y1 = orientation(positions[1][0], positions[1][1], i)
        x2, y2 = orientation(positions[2][0], positions[2][1], i)
        x3, y3 = orientation(positions[3][0], positions[3][1], i)

        dx, dy = fixed_points[1][0] - x1, fixed_points[1][1] - y1

        if ((x1 + dx, y1 + dy) == fixed_points[1] and
            (x2 + dx, y2 + dy) == fixed_points[2] and
                (x3 + dx, y3 + dy) == fixed_points[3]):

            target_x, target_y = orientation(
                positions[target_light][0], positions[target_light][1], i)
            puzzle.submit_answer_two(f"{target_x + dx},{target_y + dy}")
            break


if __name__ == "__main__":
    solve()
