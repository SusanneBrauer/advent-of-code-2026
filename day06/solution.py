import csv

with open('day06/input.csv', 'r') as input_file:
    input_content = csv.reader(input_file, delimiter='-')
    instruction_manual = dict(input_content)

# assumptions for a square field:
    # square filed, so 4 corners
    # corners have to have 2 connection 
    # spots a long the sides have 3 connections
    # central slots have 4 connections
    # the slot at the should have the same distance to all sides

light_connections = {}

# ensure every light has all its connections listed
for light in instruction_manual:
    if light not in light_connections:
        light_connections[light] = set()
    instruction_manual[light] = instruction_manual[light].split(",")
    for connection in instruction_manual[light]:
        light_connections[light].add(connection)
        if connection not in light_connections:
            light_connections[connection] = set()
        light_connections[connection].add(light)

# determine category of field position based on numbers of connections 
field_corners = []
field_sides = []
field_centre = []

for light in light_connections:
    if len(light_connections[light]) == 2:
        field_corners.append(light)
    elif len(light_connections[light]) == 3:
        field_sides.append(light)
    elif len(light_connections[light]) == 4:
        field_centre.append(light)

field_corners.sort()
field_sides.sort()
field_centre.sort()

# map on of the sides starting at a corner
side = [field_corners[0]]
# starting with the first of the 2 light connected to the. corner find the next connected light that is also a side light step by step till we get to another corner light
starting_light_connections_list = list(light_connections[field_corners[0]])
starting_light_connections_list.sort()
next_light = starting_light_connections_list[0]
side.append(next_light)
while next_light not in field_corners:
    next_light_connections = light_connections[next_light]
    for connection in next_light_connections:
        if (connection in field_sides or connection in field_corners) and connection != side[-2]:
            new_light = connection
    next_light = new_light
    side.append(next_light)

# the field is a square, so all sides are the same length and the centre light is in line with the mid point light of the sides
# find length of side from the side that was mapped
side_length = len(side)
midpoint_light = side[side_length//2]
pre_midpoint_light = side[(side_length//2) - 1]
post_midpoint_light = side[(side_length//2) + 1]
# from mid point of mapped side map line to the other side
# get connection for midpoint light that are not the pre and post light    
# follow the mid point line to ensure following the correct orientation to the mid point of that line ((len(side)//2) - 1) steps to the centre
midpoint_light_connections = light_connections[midpoint_light]
for connection in midpoint_light_connections:
    if connection != pre_midpoint_light and connection != post_midpoint_light:
        midpoint_light_centre_connection = connection

pre_midpoint_light_connections = light_connections[pre_midpoint_light]
for connection in pre_midpoint_light_connections:
    if connection not in side:
        pre_midpoint_light_centre_connection = connection

post_midpoint_light_connections = light_connections[post_midpoint_light]
for connection in post_midpoint_light_connections:
    if connection not in side:
        post_midpoint_light_centre_connection = connection

centre_line = [midpoint_light, midpoint_light_centre_connection]
pre_centre_line = [pre_midpoint_light, pre_midpoint_light_centre_connection]
post_centre_line = [post_midpoint_light, post_midpoint_light_centre_connection]

while len(centre_line) < (side_length//2) + 1:
    current_step_pre_centre_connections = light_connections[pre_centre_line[len(centre_line) - 1]]
    current_step_post_centre_connections = light_connections[post_centre_line[len(centre_line) - 1]]
    current_step_centre_connections = light_connections[centre_line[len(centre_line) - 1]]


    for connection in current_step_centre_connections:
        if connection != centre_line[len(centre_line) - 2] and connection != pre_centre_line[len(centre_line) - 1] and connection != post_centre_line[len(centre_line) - 1]:
            next_centre_light = connection
    centre_line.append(next_centre_light)

    for connection in current_step_pre_centre_connections:
        if centre_line[len(centre_line) - 1] in light_connections[connection] and connection != centre_line[len(centre_line) - 2]:
            next_pre_centre_light = connection
    pre_centre_line.append(next_pre_centre_light)

    for connection in current_step_post_centre_connections:
        if centre_line[len(centre_line) - 1] in light_connections[connection] and connection != centre_line[len(centre_line) - 2]:
            next_post_centre_light = connection
    post_centre_line.append(next_post_centre_light)

centre_line_length = len(centre_line)

print(pre_centre_line)
print(centre_line)
print(post_centre_line)
print(f'{centre_line_length} from {(len(side)//2) + 1}')
print(f'Centre Light: {centre_line[-1]}')