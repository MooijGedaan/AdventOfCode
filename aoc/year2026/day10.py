from collections import deque

def parse_input(data: list[list[str]]) -> list[str]:
    """Parse the input data.

    Args:
        data: Raw input string

    Returns:
        Parsed data structure
    """
    return data.strip().splitlines()

def possible_directions(grid: str, pos: tuple[int]) -> list[tuple[int, int]]:
    result = []
    if pos[1] > 0 and grid[pos[1] - 1][pos[0]] != "#":
        result.append((pos[0], pos[1] - 1))
    if pos[0] < len(grid[pos[1]]) and grid[pos[1]][pos[0] + 1] != "#":
        result.append((pos[0] + 1, pos[1]))
    if pos[1] < len(grid) and grid[pos[1] + 1][pos[0]] != "#":
        result.append((pos[0], pos[1] + 1))
    if pos[0] > 0 and grid[pos[1]][pos[0] - 1] != "#":
        result.append((pos[0] - 1, pos[1]))
    return result

def find_all_starts(grid: list[list[str]]) -> list[tuple[int, int]]:
    starting_positions = []
    for y, _ in enumerate(grid):
        for x, _ in enumerate(grid[y]):
            if grid[y][x] == "@":
                starting_positions.append((x, y))
    return starting_positions

def shortest_dist_one_robot(at_pos: tuple[int, int], grid: list[list[str]]) -> int:
    dist = {at_pos: 0}
    queue = deque([at_pos])

    while queue:
        # Popleft and try walk until 'S' is found
        node = queue.popleft()
        if grid[node[1]][node[0]] == "S":
            return dist[node]
        # Determine the directions we could walk towards
        for nb in possible_directions(grid, node):
            if nb not in dist:
                # Keep track of number of steps
                dist[nb] = dist[node] + 1
                # and save them in a queue (BFS style)
                queue.append(nb)

def part1(data: str) -> str:
    grids = [block.splitlines() for block in data.strip().split("\n\n")]
    overal_dist = 1

    # Get starting position (@)
    for grid in grids:
        grid_dist = 0
        for at_pos in find_all_starts(grid):
                grid_dist += shortest_dist_one_robot(at_pos, grid)
        overal_dist *= grid_dist
        
    return overal_dist
            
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
