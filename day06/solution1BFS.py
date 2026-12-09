import csv
from collections import deque

with open('day06/input.csv', 'r') as input_file:
    input_content = csv.reader(input_file, delimiter='-')
    instruction_manual = dict(input_content)

# Trying Breadth-First-Search to solve the problem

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

# find the corners
field_corners = []

for light in light_connections:
    if len(light_connections[light]) == 2:
        field_corners.append(light)

field_corners.sort()

corner_graphs = []
for corner in field_corners:
    starting_light = corner

    viewed_lights = {starting_light: 0}
    distances = [0]
    queue = deque([starting_light])


    while queue:
        current_light = queue.popleft()
        current_distance = viewed_lights[current_light]

        for connected_light in light_connections[current_light]:
            if connected_light not in viewed_lights:
                viewed_lights[connected_light] = current_distance + 1
                queue.append(connected_light)

    corner_graphs.append(viewed_lights)

for light in light_connections:
    distances = set()

    for graph in corner_graphs:
        distances.add(graph[light])

    if len(distances) == 1:
        centre = light
        break

print(centre)