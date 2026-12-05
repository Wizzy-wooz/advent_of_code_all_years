from pathlib import Path


def minimum_instructions(barcode: str) -> int:
    """Return the shortest repeating instruction sequence matching a barcode."""
    known = [(index, color) for index, color in enumerate(barcode) if color != "?"]

    # A completely illegible barcode can be printed with any one color.
    if not known:
        return 1

    for length in range(1, len(barcode) + 1):
        instructions: dict[int, str] = {}
        for index, color in known:
            slot = index % length
            previous = instructions.setdefault(slot, color)
            if previous != color:
                break
        else:
            return length

    # The full barcode is always a valid instruction sequence.
    return len(barcode)


def solve(data: str) -> tuple[int, int]:
    barcodes = [line.strip() for line in data.splitlines() if line.strip()]
    part1 = sum(minimum_instructions(barcode) for barcode in barcodes)

    # Part 2 interprets line breaks as noise within one long barcode.
    combined_barcode = "".join(barcodes)
    part2 = minimum_instructions(combined_barcode)
    return part1, part2


def part1(data: str) -> int:
    return solve(data)[0]


def part2(data: str) -> int:
    return solve(data)[1]


if __name__ == "__main__":
    data = Path(__file__).with_name("input.txt").read_text()
    first, second = solve(data)
    print("Part 1:", first)
    print("Part 2:", second)
