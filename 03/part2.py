from aocd import get_data

EXAMPLE = """.#...
....#
.....
#....
...#."""

data = get_data(year=2026, day=3)

def parse_world(data: str) -> set[tuple[int, int]]:
    world = set()
    for y, line in enumerate(data.split("\n")):
        line = line.strip()
        for x, char in enumerate(line):
            if char == "#":
                world.add((x, y))
            # world[x, y] = (char == "#")
    return world

def generate_permutations(r: int) -> list[tuple[int, int]]:
    """Generates all the ways that (x + y) can sum to r"""
    return [(r - i, i) for i in range(1, r + 1)]

def solve(data: str):
    world = parse_world(data)
    print(world)
    max_x = max(k[0] for k in world)
    max_y = max(k[1] for k in world)
    known_squares = set()

    for (x1, y1) in world:
        for r in range(1, max(max_x, max_y)):
            options = generate_permutations(r + 1)
            for option in options:
                x2, y2 = x1 + option[0], y1 + option[1]
                x3, y3 = x2 + option[1], y2 - option[0]
                x4, y4 = x3 - option[0], y3 - option[1]
                if (x2, y2) in world and (x3, y3) in world and (x4, y4) in world:
                    coords = tuple(sorted([(x1, y1), (x2, y2), (x3, y3), (x4, y4)]))
                    known_squares.add(coords)

    print(known_squares)
    return len(known_squares)



if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == 1
    print("--------")
    print(solve(data))

