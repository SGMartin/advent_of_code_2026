import itertools

# small puzzle input, better to CP it
example_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
my_puzzle_input = "[bksp] [0->3] [*6] [7] [oct] [*8] [1] [1->9] [/2]"


def press_number(number:int, stack:int) -> int:
    stack = int(f"{stack}{number}")
    return stack

def multiply_by(number:int, stack: int) -> int:
    return stack * number

def divide_by(number: int, stack: int) -> int:
    return stack // number # round down

def replace_all_to(original: int, replacement: int, stack: int) -> int:
    stack = str(stack)
    stack = int(stack.replace(str(original), str(replacement)))
    return stack

def octal_replacement(stack:int) -> int:
    octal_replace = f"{stack:o}"
    return int(octal_replace)

"""
def bksp(stack: int) -> int:
    if len(str(stack)) < 2:
        stack = 0
    else:
        stack = int(str(stack)[0:-1])

    return stack

"""

def bksp(stack: int) -> int:
    # Same as the previous implementation but faster
    # With a single digit, dividing by 10 gives 0 rounded down
    # WIth more, will remove the right most one
    return stack // 10

def parse_instruction(instruction: str, stack: int):

    instruction = instruction.strip("[")
    instruction = instruction.rstrip("]")

    if instruction.isdigit():
        stack = press_number(int(instruction), stack=stack)
    elif instruction == "bksp":
        stack = bksp(stack=stack)
    elif instruction[0] == "*":
        stack = multiply_by(int(instruction[1:]), stack)
    elif instruction[0] == "/":
        stack = divide_by(int(instruction[1:]), stack)
    elif instruction == "oct":
        stack = octal_replacement(stack)
    elif "->" in instruction:
        a, b = instruction.split("->")
        stack = replace_all_to(int(a), int(b), stack)
    else:
        raise ValueError(f"Unknown instruction: {instruction}")

    return stack


def solve_part_1(puzzle_input: str) -> int:
    buttons = puzzle_input.split(" ")

    one_but_combinations = itertools.product(buttons, repeat = 1)
    two_but_combinations = itertools.product(buttons, repeat = 2)
    three_but_combinations = itertools.product(buttons, repeat = 3)

    all_different_numbers = set()

    for comb in itertools.chain(one_but_combinations, two_but_combinations, three_but_combinations):

        stack = 0
        for instruction in comb:
            stack = parse_instruction(instruction=instruction, stack=stack)
        all_different_numbers.add(stack)

    return sum(all_different_numbers)


def solve_part_2(puzzle_input: str) -> int:
    buttons = puzzle_input.split(" ")

    seen_numbers = {0}
    numbers_to_explore = [0]

    while(numbers_to_explore):
        new_number_to_explore = numbers_to_explore.pop()

        for button in buttons:
            resulting_number = parse_instruction(button, new_number_to_explore)

            if resulting_number > 9999:
                resulting_number = new_number_to_explore
            else:
                if resulting_number not in seen_numbers:
                    seen_numbers.add(resulting_number)
                    numbers_to_explore.append(resulting_number)

    return sum(seen_numbers)


assert solve_part_1(example_input) == 4268
assert solve_part_2(example_input) == 35332647

print(f"Part 1 answer is {solve_part_1(my_puzzle_input)}")
print(f"Part 2 answer is {solve_part_2(my_puzzle_input)}")