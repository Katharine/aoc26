from aocd import get_data

EXAMPLE = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""

data = get_data(year=2026, day=4)

def instruction_acceptable(instruction: str, barcode: str) -> bool:
    instructions = list(instruction)
    for i, c in enumerate(barcode):
        ii = i % len(instructions)
        if instructions[ii] == c:
            continue
        if c == '?':
            continue
        if instructions[ii] == '?':
            instructions[ii] = c
            continue
        return False
    return True

def solve_barcode(barcode: str) -> int:
    shortest_length = len(barcode)
    for l in range(len(barcode), 0, -1):
        sub_barcode = barcode[:l]
        if instruction_acceptable(sub_barcode, barcode):
            shortest_length = l
    return shortest_length

def solve(data: str):
    total = 0
    for barcode in [data.replace('\n', '')]:
        barcode = barcode.strip()
        total += solve_barcode(barcode)
    return total


if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == 16
    print("--------")
    print(solve(data))
