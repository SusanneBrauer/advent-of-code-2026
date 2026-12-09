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
    connections = instruction_manual[light].split(",")
    for connection in connections:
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

def cornerBFS(corner: str) -> dict:
    starting_light = corner

    viewed_lights = {starting_light: 0}
    queue = deque([starting_light])

    while queue:
        current_light = queue.popleft()
        current_distance = viewed_lights[current_light]

        for connected_light in light_connections[current_light]:
            if connected_light not in viewed_lights:
                viewed_lights[connected_light] = current_distance + 1
                queue.append(connected_light)

    return viewed_lights

ref_corner_graph = cornerBFS(field_corners[0])
ref_corner_to_corners = []
for corner in field_corners:
    ref_corner_to_corners.append(ref_corner_graph[corner])

reference_corner = field_corners[0]
opposite_corner = field_corners[ref_corner_to_corners.index(max(ref_corner_to_corners))]
adjacent_corners = []
for corner in field_corners:
    if corner != reference_corner and corner != opposite_corner:
        adjacent_corners.append(corner)

adj1_corner_graph = cornerBFS(adjacent_corners[0])

for light in light_connections:
    if ref_corner_graph[light] == ref_corner_graph[opposite_corner]/2 and adj1_corner_graph[light] == ref_corner_graph[opposite_corner]/2:
        centre = light
        break

print(centre)