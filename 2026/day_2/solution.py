from pathlib import Path


COLORS = "roygbv"
MAX_DISTANCE_ORDER = "rvbgyo"


def distance(current: int, target: int) -> int:
    """Return the forward distance to the next waypoint of target's color."""
    return (target - current) % len(COLORS) or len(COLORS)


def travel(program: str) -> int:
    position = 0  # The robot starts at a red waypoint.
    total = 0
    for color in program:
        target = COLORS.index(color)
        total += distance(position, target)
        position = target
    return total


def solve(data: str) -> tuple[int, int]:
    program = data.strip()
    part1 = travel(program)

    # For the maximum distance, group matching colors together. Repeated
    # instructions for the current color each require a full lap (6 steps).
    # Visiting the remaining colors in reverse ring order maximizes each
    # transition between groups.
    order = {color: i for i, color in enumerate(MAX_DISTANCE_ORDER)}
    rearranged = "".join(sorted(program, key=order.__getitem__))
    return part1, travel(rearranged)


def part1(data: str) -> int:
    return solve(data)[0]


def part2(data: str) -> int:
    return solve(data)[1]


if __name__ == "__main__":
    data = Path(__file__).with_name("input.txt").read_text()
    first, second = solve(data)
    print("Part 1:", first)
    print("Part 2:", second)
