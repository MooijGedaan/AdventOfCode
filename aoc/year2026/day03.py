import itertools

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
    # Different approach for part 2
    # Build up all tree locations first, in a set.
    # Then loop over them. For each, take another point.
    # Take their distance, and assess if there is a tree

    x = []
    num_squares = 0

    for line in data.split():
        x.append(line)

    tree_locations = set()

    for i, line in enumerate(x):
        for j, char in enumerate(line):
            if char == "#":
                tree_locations.add((i,j))

    for tree1, tree2 in itertools.combinations(tree_locations, 2):
        dx = tree2[0] - tree1[0]
        dy = tree2[1] - tree1[1]

        # Check 'left' orientation
        x3_left = tree1[0] - dy
        y3_left = tree1[1] + dx
        x4_left = tree2[0] - dy
        y4_left = tree2[1] + dx

        if (x3_left, y3_left) in tree_locations and (x4_left, y4_left) in tree_locations:
            num_squares += 1

        # Check 'right' orientation
        x3_right = tree1[0] + dy
        y3_right = tree1[1] - dx
        x4_right = tree2[0] + dy
        y4_right = tree2[1] - dx

        if (x3_right, y3_right) in tree_locations and (x4_right, y4_right) in tree_locations:
            num_squares += 1

    # Because we check both sides of every pair
    # each square is found four times
    return num_squares // 4

if __name__ == "__main__":
    from aoc.utils import read_input
    import os

    # Get day number
    day_str = os.path.splitext(os.path.basename(__file__))[0]
    day = int(day_str[-2:])

    # Get year number
    year_dir = os.path.basename(os.path.dirname(__file__))
    year = int(year_dir[-4:])

    data = read_input(day, year, False)
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
