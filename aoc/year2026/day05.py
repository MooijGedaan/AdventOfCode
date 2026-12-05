import itertools
import math

def parse_input(data: str) -> list[str]:
    """Parse the input data.

    Args:
        data: Raw input string

    Returns:
        Parsed data structure
    """
    return data.strip().splitlines()

def part1(data: str) -> str:
    instructions = []
    for inst in data.split(" "):
        instructions.append(inst[1:len(inst) - 1])

    found_values = set()

    for i in range(1, 4):
        for perm in itertools.product(instructions, repeat=i):
            num = 0
            for inst in perm:
                if inst[0] == "*":
                    num *= int(inst[1])
                elif inst[0] == "/":
                    num = math.floor(num / int(inst[1]))
                elif len(inst) == 4 and inst[1] == "-":
                    num = int(str(num).replace(inst[0], inst[3]))
                elif inst == "oct":
                    num = int(oct(num)[2:])
                elif inst == "bksp":
                    if num <= 9:
                        num = 0
                    else:
                        num = math.floor(num / 10)
                elif len(inst) == 1:
                    if num == 0:
                        num = int(inst[0])
                    else:
                        num = int(str(num) + f"{inst[0]}")
            found_values.add(num)
    return sum(found_values)
            
def part2(data: str) -> int:
    instructions = []
    for inst in data.split(" "):
        instructions.append(inst[1:len(inst) - 1])

    found_values = {0}
    to_check = {0}

    while to_check:
        next_check = set()
        for num in to_check:
            for inst in instructions:
                new_num = num
                if inst[0] == "*":
                    new_num = num * int(inst[1])
                elif inst[0] == "/":
                    new_num = math.floor(num / int(inst[1]))
                elif len(inst) == 4 and inst[1] == "-":
                    new_num = int(str(num).replace(inst[0], inst[3]))
                elif inst == "oct":
                    new_num = int(oct(num)[2:])
                elif inst == "bksp":
                    new_num = 0 if num <= 9 else math.floor(num / 10)
                elif len(inst) == 1:
                    new_num = int(inst[0]) if num == 0 else int(str(num) + inst[0])

                if new_num <= 9999 and new_num not in found_values:
                    found_values.add(new_num)
                    next_check.add(new_num)
        to_check = next_check

    return sum(found_values)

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
