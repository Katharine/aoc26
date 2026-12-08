from aocd import get_data

EXAMPLE = """Seed: abcde
Password start: 60
Password length: 8"""

data = get_data(year=2026, day=8)

def run_step(step: int, inp: list[str]):
    inp.extend(reversed(inp[step:step*2+1]))

FINAL_STEP = 14142136
FINAL_STEP_START = 99999998250180
BIG_NUMBER = 100000000000000

def run_to_length(inp: str, required_length: int) -> str:
    i = 0
    length = len(inp)
    buf = list(inp)
    while len(buf) < required_length:
        run_step(i, buf)
        i += 1
        print(i, len(buf))

    print(f"Got to length {required_length} (actually {len(buf)}) after {i} steps")
    return ''.join(buf)


def solve(data: str) -> str:
    lines = data.strip().split("\n")
    _, seed = lines[0].split(": ")
    _, start = lines[1].split(": ")
    _, length = lines[2].split(": ")
    start = int(start) + BIG_NUMBER
    length = int(length)

    prefix = run_to_length(seed, FINAL_STEP * 2 + 1)
    final_step_part = prefix[FINAL_STEP:FINAL_STEP*2-1][::-1]
    print((final_step_part.count('edebcaac')))
    import re
    offset_start = start - FINAL_STEP_START - len(seed) - 1
    print(list(x.start(0) - offset_start for x in re.finditer(r'edebcaac', final_step_part)))
    print(offset_start)

    return final_step_part[offset_start:offset_start+length]


if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == "edebcaac"
    print("--------")
    print(solve(data))
