from collections import Counter

def parse_input(data: str) -> list[str]:
    """Parse the input data.

    Args:
        data: Raw input string

    Returns:
        Parsed data structure
    """
    return data.strip().splitlines()

def part1(data: str) -> str:
    x = []
    num_squares = 0

    for line in data.split():
        x.append(line)

    for i_line, line in enumerate(x):
        left_positions = []
        for i_char, char in enumerate(line):
            if char == "#" and len(left_positions) > 0:
                for left in left_positions:
                    # We have a top left and top right position
                    # Calculate bottom positions and check for tree
                    dist = i_char - left

                    if len(x) <= i_line + dist: # Out of bounds
                        continue
                    elif x[i_line + dist][left] == "#" and x[i_line + dist][i_char] == "#":
                        num_squares += 1
                left_positions.append(i_char)
            elif char == "#":
                left_positions.append(i_char)
    return num_squares


def part2(data: str) -> str:
    x = []
    num_squares = 0

    for line in data.split():
        x.append(line)

    for i_line, line in enumerate(x):
        left_positions = []
        for i_char, char in enumerate(line):
            if char == "#" and len(left_positions) > 0:
                for left in left_positions:
                    # We have a top left and top right position
                    # Calculate bottom positions and check for tree
                    dist = i_char - left

                    if len(x) <= i_line + dist: # Out of bounds
                        continue
                    elif x[i_line + dist][left] == "#" and x[i_line + dist][i_char] == "#":
                        num_squares += 1
                left_positions.append(i_char)
            elif char == "#":
                left_positions.append(i_char)
    return num_squares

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
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
