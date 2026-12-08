from aocd import get_data

EXAMPLE = """Seed: abcde
Password start: 60
Password length: 8"""

data = get_data(year=2026, day=8)

def run_step(step: int, inp: str) -> str:
    return inp + inp[step:step*2+1][::-1]

def solve(data: str) -> str:
    lines = data.strip().split("\n")
    _, seed = lines[0].split(": ")
    _, start = lines[1].split(": ")
    _, length = lines[2].split(": ")
    start = int(start)
    length = int(length)
    result = seed
    i = 0
    while len(result) < start + length - 1:
        result = run_step(i, result)
        i += 1
        print(i, len(result))
    password = result[start-1:start+length-1]
    return password


if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == "dceacbed"
    # print("--------")
    # print(solve(data))
