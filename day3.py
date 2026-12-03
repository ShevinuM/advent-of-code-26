import numpy as np
from pathlib import Path


def part1(bool_grid):
    total_squares = 0
    # (x,y) , (x+a,y), (x+a,y+a), (x,y+a)
    for a in range(1, min(bool_grid.shape), 1):
        valid_squares = (
            bool_grid[:-a, :-a]
            & bool_grid[a:, :-a]
            & bool_grid[a:, a:]
            & bool_grid[:-a, a:]
        )
        total_squares += int(np.sum(valid_squares))
    return total_squares


def part2(bool_grid):
    total_squares = 0
    # (x+b, y) , (x+a+b, y-b) , (x,y-a), (x+a, y-a-b)
    for a in range(1, min(bool_grid.shape), 1):
        b = 0
        while a + b < min(bool_grid.shape):
            if b == 0:
                valid_squares = (
                    bool_grid[:-a, a:]
                    & bool_grid[a:, a:]
                    & bool_grid[:-a, :-a]
                    & bool_grid[a:, :-a]
                )
            else:
                valid_squares = (
                    bool_grid[b:-a, a + b :]
                    & bool_grid[a + b :, a:-b]
                    & bool_grid[: -a - b, b:-a]
                    & bool_grid[a:-b, : -a - b]
                )
            total_squares += int(np.sum(valid_squares))
            b += 1
    return total_squares


def day3(inp):
    grid = np.array([list(row) for row in inp])
    bool_grid = grid == "#"
    print(f"Part 1 -> {part1(bool_grid)}")
    print(f"Part 2 -> {part2(bool_grid)}")


def run():
    folder = Path("./inputs/day3")
    for item in folder.iterdir():
        with open(item, "r") as f:
            print(f"{item}")
            inp = f.read().splitlines()
            res = day3(inp)
            print("\n")


run()
