def parse_input(data: str) -> list[str]:
    """Parse the input data.

    Args:
        data: Raw input string

    Returns:
        Parsed data structure
    """
    return data.strip().splitlines()


def part1(data: str, pass_start_adjustment: int) -> str:
    seed = ""
    pass_start = pass_start_adjustment
    pass_length = 0

    for line in data.split("\n"):
        parts = line.split(": ")

        if parts[0] == "Seed":
            seed = parts[1]
        if parts[0] == "Password start":
            pass_start += int(parts[1])
        if parts[0] == "Password length":
            pass_length = int(parts[1])

    i = 0

    while True:
        to_add = []
        left_to_add = i + 1
        print(f"{ (len(seed) / pass_length + pass_start) * 100}")
        if len(seed) > pass_length + pass_start:
            return seed[pass_start - 1: pass_start + pass_length - 1]
        while left_to_add > 0:
            to_add.append(seed[i + left_to_add - 1])
            left_to_add -= 1
        for adding in to_add:
            seed += adding
        i += 1
            
def part2(data: str) -> int:
    return part1(data, 100000000000000)

if __name__ == "__main__":
    from aoc.utils import read_input
    import os

    # Get day number
    day_str = os.path.splitext(os.path.basename(__file__))[0]
    day = int(day_str[-2:])

    # Get year number
    year_dir = os.path.basename(os.path.dirname(__file__))
    year = int(year_dir[-4:])

    data = read_input(day, year, True)
    print(f"Part 1: {part1(data, 0)}")
    print(f"Part 2: {part2(data)}")
