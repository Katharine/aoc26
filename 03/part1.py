from aocd import get_data

EXAMPLE = """.##..
.##.#
.....
#.##.
..##."""

data = get_data(year=2026, day=3)

def parse_world(data: str) -> set[tuple[int, int]]:
    world = set()
    for y, line in enumerate(data.split("\n")):
        line = line.strip()
        for x, char in enumerate(line):
            if char == "#":
                world.add((x, y))
    return world

def solve(data: str):
    world = parse_world(data)
    print(world)
    known_squares = set()

    for (x1, y1) in world:
        for (x2, y2) in world:
            if (x1, y2) in world and (x2, y1) in world:
                if abs(x1 - x2) != abs(y1 - y2):
                    continue
                coords = tuple(sorted([(x1, y1), (x2, y2), (x1, y2), (x2, y1)]))
                if len(set(coords)) != 4:
                    continue
                known_squares.add(coords)
                print(f"Got square {coords} - x1 {x1}, y1 {y1}, x2 {x2}, y2 {y2}")

    print(known_squares)
    return len(known_squares)


if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == 1
    print("--------")
    print(solve(data))
