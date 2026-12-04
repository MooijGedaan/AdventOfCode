def parse_input(data: str) -> list[str]:
    """Parse the input data.

    Args:
        data: Raw input string

    Returns:
        Parsed data structure
    """
    return data.strip().splitlines()

def equal_words(word1: str, word2: str) -> tuple[str, str]:
    for i, _ in enumerate(word1):
        if len(word2) <= i:
            return (word1, word2)
        if word1[i] == "?" and word2[i] == "?":
            continue
        elif word1[i] == "?":
            word1 = f'{word1[:i]}{word2[i]}{word1[i+1:]}'
        elif word2[i] == "?":
            word2 = f'{word2[:i]}{word1[i]}{word2[i+1:]}'
        elif word1[i] != word2[i]:
            return ("", "")
    return (word1, word2)

def equal_words_repeated(sequence: str, length: int) -> bool:
    i = 0
    while ((i - 1) * length) + 2 * length <= len(sequence):
        starting_point = length * i
        range_word1 = (starting_point, starting_point + length)
        range_word2 = (starting_point + length, starting_point + (2 * length))
        word1 = sequence[range_word1[0] : range_word1[1]]
        word2 = sequence[range_word2[0] : range_word2[1]]
        (u_word1, u_word2) = equal_words(word1, word2)
        if u_word1 == "" and u_word2 == "":
            return False
        if word1 != u_word1:
            sequence = f"{sequence[:starting_point]}{u_word1}{sequence[starting_point + length:]}"
        if word2 != u_word2:
            sequence = f"{sequence[:starting_point + length]}{u_word2}{sequence[starting_point + (2 * length):]}"
        i += 1
    return True

def part1(data: str) -> str:
    lengths = []
    for seq in data.split():
        # Try a chunk of length L
        for L in range(1, len(seq) + 1):
            if equal_words_repeated(seq, L):
                lengths.append(L)
                break
    return sum(lengths)

def part2(data: str) -> str:
    long_str = ""
    for line in data.split():
        long_str += line
    return part1(long_str)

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
