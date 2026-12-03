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
    # Get three most common values
    most_common = Counter(data.split("\n")).most_common(3)

    # Multiply them
    result = 1
    for num, _ in most_common:
        result *= int(num)
    
    return result

def part2(data: str) -> str:
    # Get three most common values
    most_common = Counter(data.split("\n")).most_common()
    least_common = most_common[len(most_common) - 3:len(most_common)]

    # Multiply them
    result = 1
    for num, _ in least_common:
        result *= int(num)
    
    return result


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
