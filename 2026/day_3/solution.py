from itertools import combinations
from pathlib import Path


def parse(data: str) -> tuple[list[str], set[tuple[int, int]]]:
    rows = [line.strip() for line in data.splitlines() if line.strip()]
    trees = {
        (row, col)
        for row, line in enumerate(rows)
        for col, cell in enumerate(line)
        if cell == "#"
    }
    return rows, trees


def count_aligned_squares(rows: list[str], trees: set[tuple[int, int]]) -> int:
    height = len(rows)
    width = len(rows[0]) if rows else 0
    total = 0

    # The upper-left corner and side length uniquely identify an aligned square.
    for top, left in trees:
        for side in range(1, min(height - top, width - left)):
            if (
                (top, left + side) in trees
                and (top + side, left) in trees
                and (top + side, left + side) in trees
            ):
                total += 1
    return total


def count_all_squares(trees: set[tuple[int, int]]) -> int:
    # Any pair of trees can be a side of a square. Rotate that side vector
    # 90 degrees in either direction to find the other two corners.
    found: set[tuple[tuple[int, int], ...]] = set()
    for (row1, col1), (row2, col2) in combinations(trees, 2):
        dr = row2 - row1
        dc = col2 - col1
        for perpendicular_row, perpendicular_col in ((-dc, dr), (dc, -dr)):
            corner3 = (row1 + perpendicular_row, col1 + perpendicular_col)
            corner4 = (row2 + perpendicular_row, col2 + perpendicular_col)
            if corner3 in trees and corner4 in trees:
                found.add(tuple(sorted(((row1, col1), (row2, col2), corner3, corner4))))
    return len(found)


def solve(data: str) -> tuple[int, int]:
    rows, trees = parse(data)
    return count_aligned_squares(rows, trees), count_all_squares(trees)


def part1(data: str) -> int:
    return solve(data)[0]


def part2(data: str) -> int:
    return solve(data)[1]


if __name__ == "__main__":
    data = Path(__file__).with_name("input.txt").read_text()
    first, second = solve(data)
    print("Part 1:", first)
    print("Part 2:", second)
