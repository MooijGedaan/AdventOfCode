from collections import deque

BETWEEN = {}
SHIFT = {}
COORDINATES = {}

def parse_input(data: str) -> list[str]:
    """Parse the input data.

    Args:
        data: Raw input string

    Returns:
        Parsed data structure
    """
    return data.strip().splitlines()

def determine_coordinate(node: str) -> int:
    # Find node in dicts
    if node in BETWEEN:
        nodes_between = BETWEEN.get(node)
        cor_left_node = determine_coordinate(nodes_between[0])
        cor_right_node = determine_coordinate(nodes_between[1])
        return ((cor_left_node[0] + cor_right_node[0]) / 2, (cor_left_node[1] + cor_right_node[1]) / 2)
    elif node in SHIFT:
        node_shift = SHIFT.get(node)
        cor_original_node = determine_coordinate(node_shift[0])
        return (cor_original_node[0] + int(node_shift[1]), cor_original_node[1] + int(node_shift[2]))
    else:
        return COORDINATES.get(node)


def part1(data: str) -> str:
    for line in data.split("\n"):
        node_name = line.split(" ")[0]

        if line.split(" ")[2] == "at":
            hor = int(line.split(" ")[3].split(",")[0])
            ver = int(line.split(" ")[3].split(",")[1])
            COORDINATES[node_name] = (hor, ver)
        elif line.split(" ")[2] == "between":
            between_first = line.split(" ")[3]
            between_second = line.split(" ")[5]
            BETWEEN[node_name] = (between_first, between_second)
        else:
            node_shifted_from = line.split(" ")[4]
            shift_hor = line.split(" ")[2].split(",")[0]
            shift_ver = line.split(" ")[2].split(",")[1]
            SHIFT[node_name] = (node_shifted_from, shift_hor, shift_ver)

    coordinates_shovel = determine_coordinate("SHOVEL")
    return f"{int(coordinates_shovel[0])},{int(coordinates_shovel[1])}"
            
def part2(data: str) -> int:
    coordinates_shovel = determine_coordinate("WQGKGN")
    return f"{int(coordinates_shovel[0])},{int(coordinates_shovel[1])}"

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
