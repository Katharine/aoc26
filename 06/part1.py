from aocd import get_data
from collections import deque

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


def find_corner_paths(lights: dict[int, set[int]]) -> tuple[list[int], list[int]]:
    corners = [k for k, v in lights.items() if len(v) == 2]
    paths = []
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            paths.append(shortest_path(lights, corners[i], corners[j]))

    shortest_route = min(enumerate(paths), key=lambda x: len(x[1]))[0]
    other_route = next(i for i, x in enumerate(paths) if len(set(paths[shortest_route]) & set(paths[i])) == 0)
    return paths[shortest_route], paths[other_route]

def solve(data: str) -> int:
    lights = parse(data)
    side_path, other_side_path = find_corner_paths(lights)
    print(f"side path: {side_path} (len {len(side_path)}), other path: {other_side_path}")
    print(f"side path len: {len(side_path)}, other path len: {len(other_side_path)}")
    side_one_center = side_path[(len(side_path) - 1) // 2]
    side_two_center = other_side_path[(len(side_path) - 1) // 2]
    print(f"side one center: {side_one_center}, side two center: {side_two_center}")
    bisect_path = shortest_path(lights, side_one_center, side_two_center)
    center_light = bisect_path[(len(bisect_path) - 1) // 2]
    print(f"bisect path: {bisect_path}")
    print(f"center light: {center_light}")
    return center_light



if __name__ == "__main__":
    example_solution = solve(EXAMPLE)
    print(f"Example: {example_solution}")
    assert example_solution == 6
    print("--------")
    print(solve(data))
