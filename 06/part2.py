from aocd import get_data
from collections import deque
import itertools

EXAMPLE = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

data = get_data(year=2026, day=6)

def parse(data: str) -> dict[int, set[int]]:
    lights = {}
    for light in data.split("\n"):
        light, connections = light.strip().split("-")
        light = int(light)
        conns = [int(x) for x in connections.split(",")]
        lights.setdefault(light, set()).update(conns)
        for conn in conns:
            lights.setdefault(conn, set()).add(light)
    return lights

def shortest_path(lights: dict[int, set[int]], a: int, b: int) -> list[int] | None:
    q = deque([(a, [a])])
    seen = set()
    while q:
        c, path = q.popleft()
        if c in seen:
            continue
        seen.add(c)
        for light in lights[c]:
            p = path + [light]
            if light == b:
                return p
            if light not in seen:
                q.append((light, p))

    return None


def find_corner_paths(lights: dict[int, set[int]]) -> list[list[int]]:
    corners = [k for k, v in lights.items() if len(v) == 2]
    paths: list[list[int]] = []
    for i in range(4):
        for j in range(4):
            if i <= j:
                continue
            paths.append(shortest_path(lights, corners[i], corners[j]))

    side_paths = sorted(paths, key=len)[:4]
    assert all(len(x) == len(side_paths[0]) for x in side_paths)
    return side_paths

def find_square_sides(lights : dict[int, set[int]]) -> list[list[int]]:
    side_paths = find_corner_paths(lights)
    #
    #  a ---- b
    #   |   |
    #  d ---- c
    #
    side_A = side_paths[0]
    point_a = side_A[0]
    side_B = next(x for x in side_paths if (x[0] == side_A[-1] or x[-1] == side_A[-1]) and x[0] != point_a and x[-1] != point_a)
    if side_B[0] != side_A[-1]:
        side_B = side_B[::-1]
    point_b = side_B[0]
    side_C = next(x for x in side_paths if (x[0] == side_B[-1] or x[-1] == side_B[-1]) and x[0] != point_b and x[-1] != point_b and x != side_B)
    if side_C[0] != side_B[-1]:
        side_C = side_C[::-1]
    point_c = side_C[0]
    side_D = next(x for x in side_paths if (x[0] == side_C[-1] or x[-1] == side_C[-1]) and x[0] != point_c and x[-1] != point_c and x != side_C)
    if side_D[0] != side_C[-1]:
        side_D = side_D[::-1]
    point_d = side_D[0]
    return [side_A, side_B, side_C, side_D]

    # at this point, a -> b -> c -> d form a square going clockwise from a, through paths A -> B -> C -> D
    # we can now make a grid, assuming that a is at coordinate (0, 0)


def make_grid(lights: dict[int, set[int]]) -> list[list[int]]:
    sides = find_square_sides(lights)
    print(sides)
    # put point a at (0, 0)
    # we can find the shortest path for each step in the parallel sides B and D to find a row, then put that into
    # the grid
    left_side = sides[1]
    right_side = sides[3][::-1]
    grid: list[list[int]] = []
    for i in range(len(sides[1])):
        left = left_side[i]
        right = right_side[i]
        row = shortest_path(lights, left, right)
        if row is None:
            raise Exception(f"No route from {left} to {right}")
        if len(row) != len(sides[0]):
            raise Exception(f"Length of row from {left} to {right} (index {i}) should be {len(sides[0])} but is {len(row)}")
        grid.append(row)

    return grid


def rotate_grid(grid: list[list[int]], rotations: int) -> list[list[int]]:
    # a b c
    # d e f
    # h g i

    # h d a
    # g e b
    # i f c

    g = grid
    for i in range(rotations):
        new_grid: list[list[int]] = []
        for i in range(len(g[0])):
            new_grid.append([x[-i - 1] for x in g])
        g = new_grid

    return g

def flip_grid_x(grid: list[list[int]]) -> list[list[int]]:
    return [x[::-1] for x in grid]

def flip_grid_y(grid: list[list[int]]) -> list[list[int]]:
    return [x[::] for x in grid[::-1]]

def find_entry(grid: list[list[int]], query: int) -> tuple[int, int]:
    for y, row in enumerate(grid):
        for x, p in enumerate(row):
            if p == query:
                return x, y
    raise Exception(f"Light {query} not found")

def verify_fixed(grid: list[list[int]], fixed_points: dict[int, tuple[int, int]]) -> tuple[int, int] | None:
    print(grid)
    f = list(fixed_points.keys())[0]
    actual_location = find_entry(grid, f)
    offset = (actual_location[0] - fixed_points[f][0], actual_location[1] - fixed_points[f][1])
    for point, (x, y) in fixed_points.items():
        offset_x, offset_y = x + offset[0], y + offset[1]
        if offset_x < 0 or offset_x >= len(grid[0]) or offset_y < 0 or offset_y >= len(grid):
            # print(f"For fixed point {point} at ({x}, {y}) (really {offset_x}, {offset_y}), out of range")
            return None
        if grid[offset_y][offset_x] != point:
            # print(f"For fixed point {point} at ({x}, {y}) (really {offset_x}, {offset_y}), expected {f} but found {grid[offset_y][offset_x]}")
            return None
        # print(f"Got {point} at ({x}, {y}) (really {offset_x}, {offset_y}), as expected.")
    return offset

def solve(data: str, query: int, fixed_points: dict[int, tuple[int, int]]) -> tuple[int, int]:
    lights = parse(data)
    grid = make_grid(lights)
    # we now need to figure out how to flip and rotate the grid so that it is correct. Just brute force all the options:

    operations = itertools.product([lambda g: g, lambda g: rotate_grid(g, 0), lambda g: rotate_grid(g, 1), lambda g: rotate_grid(g, 2), lambda g: rotate_grid(g, 3)], [lambda g: g, lambda g: flip_grid_x(g), lambda g: flip_grid_y(g), lambda g: flip_grid_x(flip_grid_y(g))])

    for op1, op2 in operations:
        og = op1(op2(grid))
        offset = verify_fixed(og, fixed_points)
        if offset is not None:
            result = find_entry(og, query)
            return (result[0] - offset[0], result[1] - offset[1])

    raise Exception(f"No valid rotation found")


if __name__ == "__main__":
    example_solution = solve(EXAMPLE, 7, {1: (11, 20), 2: (10 ,22), 3: (12, 20)})
    print(f"Example: {example_solution}")
    assert example_solution == (12, 22)
    print("--------")
    print(solve(data, 2026, {1: (47, 30), 2: (29, 59), 3: (56, 35)}))
