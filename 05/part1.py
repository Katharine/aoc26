from aocd import get_data
import itertools

EXAMPLE = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

data = get_data(year=2026, day=5)

class Instruction:
    def operate(self, value: int) -> int:
        raise NotImplementedError

class Literal(Instruction):
    def __init__(self, value):
        self.value = value
    def operate(self, value):
        if value == 0:
            return self.value
        else:
            return value * 10 + self.value

    def __repr__(self):
        return f"Literal({self.value})"

class Multiply(Instruction):
    def __init__(self, value):
        self.value = value

    def operate(self, value):
        return value * self.value

    def __repr__(self):
        return f"Multiply({self.value})"

class Divide(Instruction):
    def __init__(self, value):
        self.value = value
    def operate(self, value):
        return value // self.value

    def __repr__(self):
        return f"Divide({self.value})"

class Oct(Instruction):
    def operate(self, value):
        return int(oct(value)[2:])

    def __repr__(self):
        return "Oct()"

class Bksp(Instruction):
    def operate(self, value):
        return value // 10

    def __repr__(self):
        return "Bksp()"

class Replace(Instruction):
    def __init__(self, v1: int, v2: int):
        self.v1 = v1
        self.v2 = v2
    def operate(self, value):
        return int(str(value).replace(str(self.v1), str(self.v2)))

    def __repr__(self):
        return f"Replace({self.v1}, {self.v2})"


def parse(instrutions: str) -> list[Instruction]:
    instrs = instrutions.split(" ")
    result = []
    for instr in instrs:
        instr = instr[1:-1] # remove brackets
        if instr == 'oct':
            result.append(Oct())
        elif instr == 'bksp':
            result.append(Bksp())
        elif instr[0] == '*':
            result.append(Multiply(int(instr[1:])))
        elif instr[0] == '/':
            result.append(Divide(int(instr[1:])))
        elif '->' in instr:
            result.append(Replace(*[int(x) for x in instr.split('->')]))
        else:
            result.append(Literal(int(instr)))

    return result

def solve(data: str) -> int:
    buttons = parse(data.strip())
    print(buttons)
    possibilities = itertools.chain(itertools.product(buttons, repeat=3), itertools.product(buttons, repeat=2), itertools.product(buttons, repeat=1))
    outputs = set()
    for possibility in possibilities:
        v = 0
        for instruction in possibility:
            # print(f"{v} - {instruction} {instruction.operate(v)}")
            v = instruction.operate(v)
        print(f"{possibility} = {v}")
        outputs.add(v)
    print(sorted(outputs))
    return sum(outputs)


if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == 4268
    print("--------")
    print(solve(data))
