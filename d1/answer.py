import collections

with open("input.txt", "r") as inventory_ids:
    inventory_ids = [int(x) for x in inventory_ids.read().splitlines()]

# Find the three most common inventory ids, ranked in descending order by frequency
counter = collections.Counter(inventory_ids)


top_three_most_common = counter.most_common(3)
top_three_less_common = counter.most_common()[-3:]

part_1_answer = top_three_most_common[0][0] * top_three_most_common[1][0] * top_three_most_common[2][0]
print(f"Part 1 answer is: {part_1_answer}")

part_2_answer = top_three_less_common[-1][0] * top_three_less_common[-2][0] * top_three_less_common[-3][0]
print(f"Part 2 answer is: {part_2_answer}")