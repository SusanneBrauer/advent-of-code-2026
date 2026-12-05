import csv

with open('day03/input_map.csv', 'r') as input_file:
    content = csv.reader(input_file)
    input_map = list(content)

input_map = [item[0] for item in input_map]
tree = '#'
squares = 0

map_tree_pairs = []
# for each map line
for line in input_map:
    # find all tree pairs and store their position on the line
    lines_tree_pairs = []
    # capture each position that has a tree in this line
    tree_positions = [position for position, map_symbol in enumerate(line) if map_symbol == tree]
    # check for all existing tree pairs
    for position in tree_positions:
        i = tree_positions.index(position) + 1
        while i < len(tree_positions):
            lines_tree_pairs.append((position, tree_positions[i]))
            i += 1
    map_tree_pairs.append(lines_tree_pairs)

# for each line of tree pairs
line_number = 0 #starting at the first line and increase for each line to keep track of line index
for line in map_tree_pairs:
    # for every tree pair
    for tree_pair in line:
        # calculate how far tress are apart
        tree_pair_distance = tree_pair[1] - tree_pair[0]
        corresponding_pair_line = line_number + tree_pair_distance
        if corresponding_pair_line < len(input_map):
            # check if line in the same distance has a tree pair in the the equivalent positions
            if tree_pair in map_tree_pairs[corresponding_pair_line]:
                #if so add 1 square too number of squares
                squares += 1
    line_number += 1

print(squares)