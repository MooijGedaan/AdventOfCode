from collections import deque

def parse_input(data: str) -> list[str]:
    """Parse the input data.

    Args:
        data: Raw input string

    Returns:
        Parsed data structure
    """
    return data.strip().splitlines()

def part1(data: str) -> str:
    d = {}
    for line in data.split():
        start = int(line.split("-")[0])

        for connection in line.split("-")[1].split(","):
            connection = int(connection)
            if d.get(start, None) == None:
                d[start] = [connection]
            else: 
                d[start].append(connection)
            if d.get(connection, None) == None:
                d[connection] = [start] 
            else: 
                d[connection].append(start)

    while True:
        # Figure out the outer ring
        outer = [k for k, nbs in d.items() if len(nbs) < 4]
    
        # Pass 2: remove
        for k in outer:
            for nb in d[k]:
                if nb in d:             # nb may be an outer node you already deleted
                    d[nb].remove(k)
            del d[k]

        if len(d.keys()) == 1:
            return list(d.keys())[0]
            
def part2(data: str) -> int:
    d = {}
    for line in data.split():
        start = int(line.split("-")[0])

        for connection in line.split("-")[1].split(","):
            connection = int(connection)
            if d.get(start, None) == None:
                d[start] = [connection]
            else: 
                d[start].append(connection)
            if d.get(connection, None) == None:
                d[connection] = [start] 
            else: 
                d[connection].append(start)
    
    # Find a corner
    positions = {}
    corner = None
    for node in d:
        if len(d.get(node)) == 2:
            positions[node] = (0,0)
            corner = node
            break

    # Set the two adjecent nodes
    an1 = d.get(corner)[0]
    an2 = d.get(corner)[1]
    positions[an1] = (1,0)
    positions[an2] = (0,1)
    queue = deque([d.get(an1), d.get(an2)])
    
    print(queue)
    while queue:
        neighbours = queue.popleft()
        for neighbour in neighbours:
            if neighbour not in positions:
                d.get(neighbour)
                queue.append(d.get(neighbour))

    # From that corner, go each direction in a BFS manner
    # Figure out their locations
    # Once everyone has a location, shift locations based on how 1, 2 and 3 are placed
        
    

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
    # print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
