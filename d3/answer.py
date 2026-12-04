import itertools

with open("input.txt") as grid:
    grid_map = [gr.rstrip() for gr in grid.readlines()]


column_length = len(grid_map[0])
row_length    = len(grid_map)

print(f"This is a {row_length} rows by {column_length} columns grid")

# Count trees
all_trees = []

for row in range(0, row_length):
    for column in range(0, column_length):
        tree = grid_map[row][column] == "#"
        if tree:
            all_trees.append((row, column))


tree_set = set(all_trees)
squares = 0

# We iterate over all trees to preserve the order of the left to right, up to bottom
# scan, so we don't have to look left. But we use the set to check

for tree, next_tree in itertools.combinations(all_trees, 2):

    if tree[0] == next_tree[0]:
         distance = next_tree[1] - tree[1]

         tree_down_tree = (tree[0] + distance, tree[1])
         tree_down_next_tree = (next_tree[0] + distance, next_tree[1])

         if tree_down_tree in tree_set and tree_down_next_tree in tree_set:
              squares +=1


print(f"Part 1 answer is {squares}")

squares_rotated = 0

for tree, next_tree in itertools.combinations(all_trees, 2):

    row_distance = next_tree[0] - tree[0]
    column_distance = next_tree[1] - tree[1]

    rotation_left = (tree[0] + column_distance, tree[1] - row_distance)
    rotation_right = (next_tree[0] + column_distance, next_tree[1] - row_distance)

    if rotation_left in tree_set and rotation_right in tree_set:
        squares_rotated += 1


# Now I have to be careful because rotations are specular so I'm counting twice
squares_rotated = squares_rotated // 2



print(f"Part 2 answer is {squares_rotated}")