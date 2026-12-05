import csv

with open('day03/input_map.csv', 'r') as input_file:
    content = csv.reader(input_file)
    input_map = list(content)

input_map = [item[0] for item in input_map]
tree = '#'
squares = []

tree_positions = []
# for each map line

line_number = 0 # starting at the first line and increase for each line to keep track of line index
for line in input_map:
    # find all tree positions
    tree_columns = [position for position, map_symbol in enumerate(line) if map_symbol == tree]
    for column in tree_columns:
        tree_positions.append((line_number, column))
    line_number += 1

trees = set(tree_positions)

# for each tree on the map
for location in tree_positions:
    # initiate variable to point at next tree
    next_location_index = tree_positions.index(location) + 1
    # for each following tree on map
    while next_location_index < len(tree_positions):
        # initalise potential square with first 2 trees
        potential_square = [location, tree_positions[next_location_index]]
        # calculate row and column form 1st to 2nd tree
        row_distance = tree_positions[next_location_index][0] - location[0]
        column_distance = tree_positions[next_location_index][1] - location[1]
        # calculate were 3rd tree should be
        row3 = tree_positions[next_location_index][0] + column_distance
        col3 = tree_positions[next_location_index][1] - row_distance
        # if 3rd tree exists where calculated
        if (row3, col3) in trees:
            # add 3rd tree to potential square
            potential_square.append((row3, col3))
            # calculate where 4th tree should be
            row4 = row3 - row_distance
            col4 = col3 - column_distance
            # add 4th tree exists where calculated
            if (row4, col4) in trees:
                # add 4th tree to potential square
                potential_square.append((row4, col4))
        # if the potential square has in fact 4 trees
        if len(potential_square) == 4:
            # sort trees to make sure square is not duplicated later
            potential_square.sort()
            # if the discovered square is not already recorded ad to the list
            if potential_square not in squares:
                squares.append(potential_square)
        # iterate to next tree
        next_location_index += 1

print(len(squares))