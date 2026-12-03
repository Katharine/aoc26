from aocd import get_data, get_puzzle

EXAMPLE = """vrvbvg"""

SEQUENCE = "rvbgyo"
BIG_SEQUENCE = "roygbv" * 100000

data = get_data(year=2026, day=2)

def get_dist(program: str):
    pos = 0
    for c in program:
        pos = BIG_SEQUENCE.index(c, pos+1)
    return pos

def solve(data):
    program = ''.join(sorted(data, key=lambda x: SEQUENCE.index(x)))
    print(f"Arranged program: {program}")
    return get_dist(program)

if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == 33
    print("--------")
    print(solve(data))
