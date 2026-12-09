import re
import numpy as np


coord_pattern = re.compile(r'^(?P<origin>\w+) is (?P<x>[+-]?\d+),(?P<y>[+-]?\d+) from (?P<target>\w+)$')


with open("example.txt", "r") as fil:
    example_location = [step.rstrip() for step in fil.readlines()]

with open("input.txt", "r") as fil:
    input_location = [light.rstrip() for light in fil.readlines()]



def parse_instructions_from_locations(locations: list) -> dict:

    location_coordinates = {}

    for instruction in locations:
        if "is at" in instruction:
            letter, coords = instruction.split(" is at ")
            x,y = coords.split(",")
            location_coordinates[letter] = ("at", int(x), int(y))

        elif "is between" in instruction:
            letter, other_letters = instruction.split(" is between ")
            other_letters = [letter for letter in other_letters.split(" and ")]
            location_coordinates[letter] = ("between", other_letters[0], other_letters[1])

        else:
            # last remaining case is the "is x, y from "
            m = coord_pattern.match(instruction)

            if m:
                location_coordinates[m.group("origin")] = ("offset", m.group("target"), int(m.group("x")), int(m.group("y")))
            else:
                print(instruction)
    return location_coordinates


def find_coordinates_for(entry_to_solve: str, instruction_set: dict) -> tuple:

    coordinates_for_entry = instruction_set[entry_to_solve]

    if coordinates_for_entry[0] == "at":
        return (coordinates_for_entry[1], coordinates_for_entry[2])

    elif coordinates_for_entry[0] == "offset":
        offset_from = coordinates_for_entry[1]
        (coord_x, coord_y) = find_coordinates_for(offset_from, instruction_set)
        offset_coords = (coord_x + coordinates_for_entry[2], coord_y + coordinates_for_entry[3])
        return offset_coords

    else:
        # x is between a and b
        first_entry = coordinates_for_entry[1]
        second_entry = coordinates_for_entry[2]

        (first_entry_x, first_entry_y) = find_coordinates_for(first_entry, instruction_set)
        (second_entry_x, second_entry_y) = find_coordinates_for(second_entry, instruction_set)

        # Now get the distances. Since this is unit 1, calculating distances,
        # halving them and adding them back to the first one is the same as the
        # mean
        return ((first_entry_x + second_entry_x) // 2, (first_entry_y + second_entry_y) // 2)
    


def build_linear_system(locations: list) -> tuple:
    names = {}

    def idx(name: str) -> int:
        if name not in names:
            names[name] = len(names)
        return names[name]

    rows = []  # (coefs {col: value}, rhs_x, rhs_y)
    for instruction in locations:
        if not instruction:
            continue
        if m := re.fullmatch(r'(\w+) is at (-?\d+),(-?\d+)', instruction):
            rows.append(({idx(m[1]): 1}, int(m[2]), int(m[3])))
        elif m := coord_pattern.match(instruction):
            # origin - target = (dx, dy)
            rows.append(({idx(m["origin"]): 1, idx(m["target"]): -1}, int(m["x"]), int(m["y"])))
        elif m := re.fullmatch(r'(\w+) is between (\w+) and (\w+)', instruction):
            # 2Z - A - B = 0
            coefs = {idx(m[1]): 2}
            for other in (m[2], m[3]):
                coefs[idx(other)] = coefs.get(idx(other), 0) - 1
            rows.append((coefs, 0, 0))
        else:
            raise ValueError(f"Unparsed line: {instruction}")

    A = np.zeros((len(rows), len(names)))
    B = np.zeros((len(rows), 2))
    for r, (coefs, bx, by) in enumerate(rows):
        for c, v in coefs.items():
            A[r, c] = v
        B[r] = (bx, by)

    return names, A, B


def solve_part_23(locations: list, target: str = "X") -> tuple:
    names, A, B = build_linear_system(locations)
    i = names[target]

    sol, *_ = np.linalg.lstsq(A, B, rcond=None)

    # Is the target fixed? Its column must be ~0 in every null-space vector
    _, s, Vt = np.linalg.svd(A)
    rank = (s > 1e-9 * s[0]).sum()
    null_space = Vt[rank:]
    determined = np.allclose(null_space[:, i], 0, atol=1e-8)

    x, y = sol[i]
    print(f"{target}: raw=({x}, {y}), determined={determined}")
    return (round(x), round(y))


def solve_part_one(instruction_set: dict) -> tuple:
    return find_coordinates_for(entry_to_solve="SHOVEL", instruction_set=instruction_set)


example_instructions = parse_instructions_from_locations(example_location)
assert solve_part_one(example_instructions) == (10185, 13797)

puzzle_answer_one = solve_part_one(parse_instructions_from_locations(input_location))
print(f"Part 1 answer is {puzzle_answer_one}")

assert solve_part_23(input_location, target="SHOVEL") == puzzle_answer_one
print(f"Part 2 answer is {solve_part_23(input_location)}")