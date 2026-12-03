from aocd import get_data

EXAMPLE = """vbgyor"""

SEQUENCE = "roygbv"

BIG_SEQUENCE = "roygbv" * 100000

data = get_data(year=2026, day=2)

def solve(program: str):
    pos = 0
    for c in program:
        pos = BIG_SEQUENCE.index(c, pos+1)
    return pos

if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == 30
    print("--------")
    print(solve(data))
