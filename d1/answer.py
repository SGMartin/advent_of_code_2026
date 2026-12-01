import collections

with open("input.txt", "r") as inventory_ids:
    inventory_ids = [int(x) for x in inventory_ids.read().splitlines()]

# Find the three most common inventory ids, ranked in descending order by frequency
counter = collections.Counter(inventory_ids)

# Get the three most common inventory ids and multiply them together
part_1_answer = counter.most_common(3)[0][0] * counter.most_common(3)[1][0] * counter.most_common(3)[2][0]

print(f"Part 1 answer is: {part_1_answer}")

# Part 2 is the same, but multiplying the three least common inventory ids together instead
part_2_answer = counter.most_common()[-3:][-1][0] * counter.most_common()[-3:][-2][0] * counter.most_common()[-3:][-3][0]

print(f"Part 2 answer is: {part_2_answer}")