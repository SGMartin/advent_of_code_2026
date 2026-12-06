from collections import defaultdict
from itertools import combinations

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

    

def solve_part_one(lights: list) -> int:

    light_grid = build_light_grid(lights=lights)

    # now, prune the grid by removing squares (n=2 connections)
    # and the whole outer border: n=3 connections
    # until we have one last light

    while len(light_grid) > 1:

        lights_to_remove = []

        lights_to_remove = [
            light_id
            for light_id, connections in light_grid.items()
            if len(connections) <= 3
        ]

        # We have to remove the lights in the corners and exterior
        # rings plus their corrsponding connections to the nexxt layer
        for k in lights_to_remove:
            for neighbour in light_grid.pop(k):
                if neighbour in light_grid:
                    light_grid[neighbour].discard(k)

    
    return next(iter(light_grid))


def is_orthogonal_pair(light_id: int, neighbours: tuple, light_grid:defaultdict) -> bool:
    # Decide, for a light A, if a pair of 2 neighbours are orthogonally connected
    # or adjacent
    # Two perpendicular pairs of light share at least one connection (forming a sqquare)
    # apart from the original
    x, y = neighbours

    common_lights = light_grid[x].intersection(light_grid[y]) - set([light_id])
    return bool(common_lights)


def solve_part_two(lights: list, anchor_set: dict, light_id: int) -> tuple:

    light_grid = build_light_grid(lights=lights)

    # The idea here is to map all possible combinations of light 1 
    # coordinate systems and see which solution is coherent with light 2 and 3  
    starts = [
    ((-1, 0), (0, -1)), ((-1, 0), (0, 1)),
    ((1, 0), (0, -1)),  ((1, 0), (0, 1)),
    ((0, -1), (-1, 0)), ((0, -1), (1, 0)),
    ((0, 1), (-1, 0)),  ((0, 1), (1, 0)),
    ]

    all_grid_alignments = []
  
    for (a_step_x, a_step_y), (b_step_x, b_step_y) in starts:

        light_positions = {1: anchor_set[1]}

        start_a, start_b = next(
        pair
        for pair in combinations(light_grid[1], 2)
        if is_orthogonal_pair(1, pair, light_grid)
        )

        # This is completely arbitraryr but all combinations can be generated
        # by either reversing the sign or exchanging x and y so...
        x0, y0 = anchor_set[1]
        
        light_positions = {
        1: (x0, y0),
        start_a: (x0 + a_step_x, y0 + a_step_y),
        start_b: (x0 + b_step_x, y0 + b_step_y),
        }

        while len(light_positions) < len(light_grid):
            current_known_positions = list(light_positions)

            for known_light in current_known_positions:

                # If all neighbours are already known, skip to the next ireation
                if all(neigh in light_positions for neigh in light_grid[known_light]):
                    continue

                for a_light, b_light in combinations(light_grid[known_light], 2):

                    if is_orthogonal_pair(known_light, (a_light, b_light), light_grid):
                        # if I already know a light and b light poisition, then I can infer the remaining one pos
                        if a_light in light_positions and b_light in light_positions:
                            (common_light,) = light_grid[a_light].intersection(light_grid[b_light]) - set([known_light])
                        
                            kx, ky = light_positions[known_light]
                            ax, ay = light_positions[a_light]
                            bx, by = light_positions[b_light]

                            new_x = ax + bx - kx
                            new_y = ay + by - ky
                            light_positions[common_light] = (new_x, new_y)
                    else:
                        if a_light in light_positions:
                            kx, ky = light_positions[known_light]
                            px, py = light_positions[a_light]
                            new_x = kx + (kx - px)
                            new_y = ky + (ky - py)
                            light_positions[b_light] = (new_x, new_y)
                        elif b_light in light_positions:
                            kx, ky = light_positions[known_light]
                            px, py = light_positions[b_light]
                            new_x = kx + (kx - px)
                            new_y = ky + (ky - py)
                            light_positions[a_light] = (new_x, new_y)

        all_grid_alignments.append(light_positions)

    for grid_alignment in all_grid_alignments:
            if all(
                grid_alignment[anchor_light] == anchor_position
                for anchor_light, anchor_position in anchor_set.items()
            ):
                return grid_alignment[light_id]

    raise ValueError("No grid alignment matches the anchors")


        

assert(solve_part_one(ex_lights) == 6)
assert solve_part_two(ex_lights, example_anchors, light_id=7) == (12, 22)

assert solve_part_two(ex_lights, example_anchors, light_id=1) == (11, 20)
assert solve_part_two(ex_lights, example_anchors, light_id=2) == (10, 22)
assert solve_part_two(ex_lights, example_anchors, light_id=3) == (12, 20)

print(f"Part 1 answer is {solve_part_one(puzzle_lights)}")
print(f"Part 2 answer is {solve_part_two(puzzle_lights, anchor_set=puzzle_anchors, light_id=2026)}")
