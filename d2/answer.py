
import collections

with open("examples.txt", "r") as prog:
    example_programs = [pr.rstrip() for pr in prog.readlines()]

with open("input.txt", "r") as puzzle_prog:
    puzzle_program = puzzle_prog.readline()


def calculate_elapsed_distance(input_program: str) -> int:

    # The pattern is always the same: r,o,y,g,b,v,r,o,y,g,b,v
    # so the maximum posible distance between two letters if 5.
    # and this is clock / modulo arit.

    hours = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }

    total_distance = 0
    current_hour = 0

    for waypoint in input_program:
        next_hour = hours[waypoint]

        # clock / modulo arithmetics.
        elapsed_time = (next_hour - current_hour) % len(hours)
        
        if elapsed_time == 0:
            elapsed_time = len(hours) # same color, full lap
        
        total_distance += elapsed_time
        current_hour = next_hour

    return total_distance


def calculate_max_distance(input_program: str) -> int:
    # Get a counter of all available letters
    available_letters = collections.Counter(input_program)

    current = 0
    max_distance = 0

    hours = {
        0: "r",
        1: "o",
        2: "y",
        3: "g",
        4: "b",
        5: "v"
    }

    for _ in range(len(input_program)):
        # more dist to less dist
        for d in range(6, 0, -1):
            target = (current + d) % len(hours)
            letter = hours[target]

            if available_letters[letter] > 0:
                available_letters[letter] -= 1

                max_distance += d
                current = target
                break

    return max_distance
            




for example_program in example_programs:
    print(f"Example program {example_program} answer is {calculate_elapsed_distance(example_program)}")
    print(f"Example program {example_program} 2nd answer is {calculate_max_distance(example_program)}")


print(f"Part 1 answer is: {calculate_elapsed_distance(puzzle_program)}")
print(f"Part 2 answer is: {calculate_max_distance(puzzle_program)}")

