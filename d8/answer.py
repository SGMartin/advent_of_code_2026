example = {
    "seed": "abcde",
    "start": 60,
    "length": 8
}


puzzle_input = {
    "seed": "krdhjtcf",
    "start": 1589,
    "length": 16
}


# Naïve part 1 for shit and giggles surely this will bite me back
def solve_part_one(input: dict) -> str:

    seed = input["seed"]
   
    # n + 1 + 2 + … + k = n + k(k+1)/2.
    # length(seed) + k(k + 1) / 2

    target = input["start"] + input["length"] - 1
    k = 0
    
    while len(seed) + k * (k + 1) // 2 < target:
        k += 1

    for step in range(1, k + 1):
        # strings start a 0
        idx_start = step - 1
        letters_to_pick = step

        substring = seed[idx_start: idx_start  + letters_to_pick][::-1]
        seed += substring

    password = seed[input["start"] - 1: input["start"] - 1 + input["length"]]

    return password


def solve_part_two(input: dict) -> str:

    seed_len = len(input["seed"])
    pw_start = input["start"]
    pw_end = pw_start + input["length"] - 1

    # Smallest step that reaches the end of the password
    last_step = 0
    while seed_len + last_step * (last_step + 1) // 2 < pw_end:
        last_step += 1


    # Why block k maps back to positions k .. 2k-1 
    # Step k reads k letters starting at position k (1-based), so it reads
    # positions k, k+1, ..., k + (k - 1). The last position read is therefore
    # 2k - 1. 

    # Those letters are appended in reverse, so the first letter written
    # is the last letter read. In a block k, the letter at distance D
    # from the start of the block (D 0 = first letter) comes from:
    # origin = (2k - 1) - D
    #
    #
    # Where block k sits in the full string 
    #
    # Step i appends i letters, so after k steps the length is the arithmetic
    # series n + 1 + 2 + ... + k = n + k(k+1)/2. Block k therefore spans:
    #
    #     n + (k-1)k/2 < p <= n + k(k+1)/2
    #
    # Why do this?
    #
    # Reads only ever reach position 2k - 1 (linear in k), while writes reach
    # n + k(k+1)/2 (quadratic in k). Generating just the first ~2k letters is
    # enough to resolve any password position via the mapping above.
    
    # Only positions up to 2 * last_step - 1 are ever read
    prefix_len_needed = 2 * last_step - 1

    prefix = input["seed"]
    for step in range(1, last_step + 1):
        read_start = step - 1  # 0-based index of the step-th letter
        prefix += prefix[read_start : read_start + step][::-1]
        if len(prefix) >= prefix_len_needed:
            break

    password = ""
    for pos in range(pw_start, pw_end + 1):
        # The password is very small  compared block size.
        # it's either k or the last one
        if pos > seed_len + (last_step - 1) * last_step // 2:
            step = last_step
        else:
            step = last_step - 1

        block_start = seed_len + (step - 1) * step // 2 + 1
        offset = pos - block_start
        source_pos = (2 * step - 1) - offset  # 1-based

        password += prefix[source_pos - 1]

    return password
        
   


assert solve_part_one(example) == "dceacbed"

print(f"Part 1 answer is {solve_part_one(puzzle_input)}")


# Of course for part 2 I need to add 100000000000000 to the starting position
example["start"] = example["start"] + 100000000000000
puzzle_input["start"] = puzzle_input["start"] + 100000000000000

print(f"Part 2 answer is {solve_part_two(puzzle_input)}")
