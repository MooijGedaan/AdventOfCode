from collections import Counter

def parse_input(data: str) -> list[str]:
    """Parse the input data.

    Args:
        data: Raw input string

    Returns:
        Parsed data structure
    """
    return data.strip().splitlines()

def distance(graph, u, v) -> int:
    dist = 0
    while u != v:
        u, w = next(iter(graph[u].items()))
        dist += w
    return dist

def part1(data: str) -> str:
    colors = ["r", "o", "y", "g", "b", "v"]
    d = {colors[i]: {colors[(i+1) % 6]: 1} for i in range(6)}
    prev = "r"
    dist = 0
    for char in data:
        if prev == char:
            dist += 6
        else:
            dist += distance(d, prev, char)
        prev = char
    return dist


def part2(data: str) -> str:
    # Start with 'r', create a set of all characters in data
    # Calculate the distance to the furthest and add this to
    # a result string. Then use part1 to calculate result dist

    colors = ["r", "o", "y", "g", "b", "v"]
    d = {colors[i]: {colors[(i+1) % 6]: 1} for i in range(6)}

    result = "r"
    data_set = set(data)
    length_original_data = len(data)

    while len(result) < length_original_data + 1:
        highest_dist = None
        highest_dist_char = None
        for char in data_set:
            if char == result[-1]:
                highest_dist = 6
                highest_dist_char = char
                break
            dist = distance(d,  result[-1], char)
            if highest_dist_char == None or dist > highest_dist:
                highest_dist = dist
                highest_dist_char = char
        result += highest_dist_char
        data = data.replace(highest_dist_char, "", 1)
        data_set = set(data)
    return part1(result[1:])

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
