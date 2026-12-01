from collections import Counter
from math import prod
from pathlib import Path


def solve(data: str) -> tuple[int, int]:
    counts = Counter(map(int, data.split()))
    ids_by_frequency = sorted(counts, key=counts.__getitem__)
    return prod(ids_by_frequency[-3:]), prod(ids_by_frequency[:3])


def part1(data: str) -> int:
    return solve(data)[0]


def part2(data: str) -> int:
    return solve(data)[1]


if __name__ == "__main__":
    data = Path(__file__).with_name("input.txt").read_text()
    most_common_product, least_common_product = solve(data)
    print("Part 1:", most_common_product)
    print("Part 2:", least_common_product)
