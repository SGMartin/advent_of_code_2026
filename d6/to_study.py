from collections import defaultdict, deque

with open("example.txt", "r") as fil:
    ex_lights = [light.rstrip() for light in fil.readlines()]

with open("input.txt", "r") as fil:
    puzzle_lights = [light.rstrip() for light in fil.readlines()]

example_anchors = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
puzzle_anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}


def parse_instruction(intruction: str) -> tuple[int, list[int]]:
    instructions = intruction.split("-")
    light_id = int(instructions[0])
    connections = [int(light) for light in instructions[1].split(",")]
    connected_graph = (light_id, connections)

    return connected_graph


def build_light_grid(lights: list) -> defaultdict:

    light_grid = defaultdict(set)
    for light_instructions in lights:
        light_id, connections = parse_instruction(light_instructions)

        light_grid[light_id].update(connections)

        for connection in connections:
            light_grid[connection].add(light_id)

    return light_grid


def get_distances_from(light_grid: dict, start_light: int) -> dict:
    # BFS: walk the grid in waves starting from start_light.
    # Returns how many wires away every light is from it.
    distances = {start_light: 0}
    lights_to_visit = deque([start_light])

    while lights_to_visit:
        current_light = lights_to_visit.popleft()

        for neighbour in light_grid[current_light]:
            if neighbour not in distances:
                distances[neighbour] = distances[current_light] + 1
                lights_to_visit.append(neighbour)

    return distances


def find_corners(light_grid: dict) -> list:
    # Corners are the only lights with exactly 2 connections
    corners = []
    for light, connections in light_grid.items():
        if len(connections) == 2:
            corners.append(light)

    return corners


def solve_part_one(lights: list) -> int:

    light_grid = build_light_grid(lights=lights)

    corner_1, corner_2, corner_3, corner_4 = find_corners(light_grid)

    distances_1 = get_distances_from(light_grid, corner_1)
    distances_2 = get_distances_from(light_grid, corner_2)
    distances_3 = get_distances_from(light_grid, corner_3)
    distances_4 = get_distances_from(light_grid, corner_4)

    # The centre is the only light at the same distance from the 4 corners
    for light in light_grid:
        if distances_1[light] == distances_2[light] == distances_3[light] == distances_4[light]:
            return light

    raise ValueError("No centre found")


def get_rows_and_columns(light_grid: dict) -> dict:
    # Gives every light a (row, column), counting from an arbitrary corner A

    corners = find_corners(light_grid)

    corner_a = corners[0]
    distances_from_a = get_distances_from(light_grid, corner_a)

    # Corner B must share a side with A: it is the closest of the other three
    corner_b = corners[1]
    for corner in corners[2:]:
        if distances_from_a[corner] < distances_from_a[corner_b]:
            corner_b = corner

    distances_from_b = get_distances_from(light_grid, corner_b)
    side_length = distances_from_a[corner_b]

    # Put A at (row 0, column 0) and B at (row 0, column side_length).
    # There are no diagonals, so for any light:
    #     distance from A = row + column
    #     distance from B = row + (side_length - column)
    # Adding them:       from_a + from_b = 2 * row + side_length
    # Subtracting them:  from_a - from_b = 2 * column - side_length
    rows_and_columns = {}
    for light in light_grid:
        from_a = distances_from_a[light]
        from_b = distances_from_b[light]

        row = (from_a + from_b - side_length) // 2
        column = (from_a - from_b + side_length) // 2

        rows_and_columns[light] = (row, column)

    return rows_and_columns


def place_grid(rows_and_columns: dict, light_1_position: tuple,
               swap_axes: bool, x_direction: int, y_direction: int) -> dict:
    # Turns (row, column) into final (x, y) for ONE of the 8 orientations,
    # always keeping light 1 on its anchor

    anchor_x, anchor_y = light_1_position
    row_of_light_1, column_of_light_1 = rows_and_columns[1]

    positions = {}
    for light, (row, column) in rows_and_columns.items():

        # How far this light is from light 1
        rows_away = row - row_of_light_1
        columns_away = column - column_of_light_1

        # Decide which of the two runs along x and which along y
        if swap_axes:
            steps_in_x = columns_away
            steps_in_y = rows_away
        else:
            steps_in_x = rows_away
            steps_in_y = columns_away

        x = anchor_x + x_direction * steps_in_x
        y = anchor_y + y_direction * steps_in_y

        positions[light] = (x, y)

    return positions


def solve_part_two(lights: list, anchor_set: dict, light_id: int) -> tuple:

    light_grid = build_light_grid(lights=lights)
    rows_and_columns = get_rows_and_columns(light_grid)

    # Try the 8 orientations and keep the one that puts
    # lights 2 and 3 on their anchors (light 1 always is)
    for swap_axes in [False, True]:
        for x_direction in [1, -1]:
            for y_direction in [1, -1]:

                positions = place_grid(
                    rows_and_columns, anchor_set[1],
                    swap_axes, x_direction, y_direction,
                )

                if positions[2] == anchor_set[2] and positions[3] == anchor_set[3]:
                    return positions[light_id]

    raise ValueError("No grid alignment matches the anchors")


assert(solve_part_one(ex_lights) == 6)
assert solve_part_two(ex_lights, example_anchors, light_id=7) == (12, 22)

assert solve_part_two(ex_lights, example_anchors, light_id=1) == (11, 20)
assert solve_part_two(ex_lights, example_anchors, light_id=2) == (10, 22)
assert solve_part_two(ex_lights, example_anchors, light_id=3) == (12, 20)

print(f"Part 1 answer is {solve_part_one(puzzle_lights)}")
print(f"Part 2 answer is {solve_part_two(puzzle_lights, anchor_set=puzzle_anchors, light_id=2026)}")