import re

from aocd import get_data
from z3.z3 import Solver, Int, sat

EXAMPLE = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

data = get_data(year=2026, day=7)

class Instruction:
    def to_z3(self):
        raise NotImplementedError

class Location(Instruction):
    def __init__(self, what: str, x: int, y: int):
        self.what = what
        self.x = x
        self.y = y

    def to_z3(self):
        x = Int(f'{self.what}_x')
        y = Int(f'{self.what}_y')
        return [(x == self.x), (y == self.y)]

class Offset(Instruction):
    def __init__(self, what: str, origin: str, x: int, y: int):
        self.what = what
        self.origin = origin
        self.x = x
        self.y = y

    def to_z3(self):
        x = Int(f'{self.what}_x')
        y = Int(f'{self.what}_y')
        origin_x = Int(f'{self.origin}_x')
        origin_y = Int(f'{self.origin}_y')
        return [(x == origin_x + self.x), (y == origin_y + self.y)]

class Midpoint(Instruction):
    def __init__(self, what: str, a: str, b: str):
        self.what = what
        self.a = a
        self.b = b

    def to_z3(self):
        x = Int(f'{self.what}_x')
        y = Int(f'{self.what}_y')
        a_x = Int(f'{self.a}_x')
        a_y = Int(f'{self.a}_y')
        b_x = Int(f'{self.b}_x')
        b_y = Int(f'{self.b}_y')
        return [(x == (a_x + b_x) / 2), (y == (a_y + b_y) / 2)]

def parse(instructions: str) -> list[Instruction]:
    parsed: list[Instruction] = []
    for instruction in instructions.split("\n"):
        instruction = instruction.strip()
        if 'is at' in instruction:
            match = re.match(r'(\w+) is at ([-\d]+),([-\d]+)', instruction)
            parsed.append(Location(match.group(1), int(match.group(2)), int(match.group(3))))
        elif 'is between' in instruction:
            match = re.match(r'(\w+) is between (\w+) and (\w+)', instruction)
            parsed.append(Midpoint(match.group(1), match.group(2), match.group(3)))
        elif 'from' in instruction:
            match = re.match(r'(\w+) is ([\d+-]+),([\d+-]+) from (\w+)', instruction)
            parsed.append(Offset(match.group(1), match.group(4), int(match.group(2)), int(match.group(3))))
    return parsed

def to_z3(instructions: list[Instruction]) -> str:
    parsed: list[Instruction] = []
    z = []
    for instruction in instructions:
        z.extend(instruction.to_z3())
    return z

def solve(data: str) -> tuple[int, int]:
    instructions = parse(data)
    z = to_z3(instructions)
    s = Solver()
    for i in z:
        s.add(i)
    if s.check() != sat:
        raise Exception("No solution exists")
    result = s.model()
    return (result[Int("SHOVEL_x")].as_long(), result[Int("SHOVEL_y")].as_long())


if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == (10185,13797)
    print("--------")
    print(solve(data))
