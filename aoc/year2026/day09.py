def parse_input(data: str) -> list[str]:
    """Parse the input data.

    Args:
        data: Raw input string

    Returns:
        Parsed data structure
    """
    return data.strip().splitlines()



def part1(data: str) -> str:
    change_occured = True
    data = [list(row) for row in data.split()]
    while change_occured:
        change_occured = False
        for y, _ in enumerate(data):
                for x, _ in enumerate(data[y]):
                    if data[y][x] == ".":
                        left    = None if x <= 0                else data[y][x-1]
                        right   = None if x >= len(data[y]) - 1 else data[y][x+1]
                        up      = None if y <= 0                else data[y - 1][x]
                        down    = None if y >= len(data) - 1    else data[y + 1][x]
            
                        forced_from_left    = left == "F" or left == "L" or left == "-"
                        forced_from_right   = right == "7" or right == "J" or right == "-"
                        forced_from_up      = up == "F" or up == "7" or up == "|"
                        forced_from_down    = down == "L" or down == "J" or down == "|"
                        forced_times = [forced_from_left, forced_from_right, forced_from_up, forced_from_down].count(True)

                        possible_left  = forced_from_left  or left  == "."
                        possible_right = forced_from_right or right == "."
                        possible_up    = forced_from_up    or up    == "."
                        possible_down  = forced_from_down  or down  == "."
                        possibilities = [possible_left, possible_right, possible_up, possible_down]
            
                        if forced_times == 2:
                            data[y][x] = "-" if forced_from_left and forced_from_right else data[y][x]
                            data[y][x] = "|" if forced_from_up and forced_from_down else data[y][x]
                            data[y][x] = "F" if forced_from_right and forced_from_down else data[y][x]
                            data[y][x] = "L" if forced_from_up and forced_from_right else data[y][x]
                            data[y][x] = "J" if forced_from_up and forced_from_left else data[y][x]
                            data[y][x] = "7" if forced_from_down and forced_from_left else data[y][x]
                            change_occured = True
                        elif possibilities.count(True) == 2:
                            data[y][x] = "-" if possible_left and possible_right else data[y][x]
                            data[y][x] = "|" if possible_up and possible_down else data[y][x]
                            data[y][x] = "F" if possible_right and possible_down else data[y][x]
                            data[y][x] = "L" if possible_up and possible_right else data[y][x]
                            data[y][x] = "J" if possible_up and possible_left else data[y][x]
                            data[y][x] = "7" if possible_down and possible_left else data[y][x]
                            change_occured = True

    cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    return sum(cost[c] * (1 + y + 1000 * x)
            for y, row in enumerate(data)
            for x, c in enumerate(row) if c in cost)
            
def part2(data: str) -> int:
    pass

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
