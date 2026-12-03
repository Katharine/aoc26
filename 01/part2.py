from aocd import get_data, get_puzzle
import math

EXAMPLE = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

data = get_data(year=2026, day=1)

def solve(data: str):
    counted = {}
    for line in data.splitlines():
        l = int(line.strip())
        counted[l] = counted.get(l, 0) + 1
    return math.prod([x[0] for x in sorted(counted.items(), key=lambda x: x[1], reverse=False)][:3])

if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == 193050
    print("--------")
    print(solve(data))
