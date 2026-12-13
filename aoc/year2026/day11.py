def parse_input(data: list[list[str]]) -> list[str]:
    """Parse the input data.

    Args:
        data: Raw input string

    Returns:
        Parsed data structure
    """
    return data.strip().splitlines()

def apply_op(val1: str, op: str, val2: str, acc: int) -> int:
    res_val = 0
    if val1 == "acc" and op == "+":
        res_val = acc + int(val2)
    elif val2 == "acc" and op == "+":
        res_val = int(val1) + acc
    elif val1 == "acc" and op == "-":
        res_val = acc - int(val2)
    elif val2 == "acc" and op == "-":
        res_val = int(val1) - acc
    return res_val

def part1(data: str) -> str:
    acc = 507
    for line in data.split("\n"):
        line = line.split("= ")[1]
        val1, op, val2 = line.split(" ")[0], line.split(" ")[1], line.split(" ")[2]
        if len(line.split(" ")) > 3:
            if line.split(" ")[5] == ">" and acc > int(line.split(" ")[6]):
                acc = apply_op(val1, op, val2, acc)
            elif line.split(" ")[5] == "<" and acc < int(line.split(" ")[6]):
                acc = apply_op(val1, op, val2, acc)
        else:
            acc = apply_op(val1, op, val2, acc)
    return acc
            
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

    data = read_input(day, year, True)
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
