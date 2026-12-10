import csv
from collections import deque
from math import isqrt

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

distances = {}

for corner in field_corners:
    distances[corner] = cornerBFS(corner)
    
corner_to_corner_distance = isqrt(len(light_connections)) - 1

def calculate_coordinates_to_ref_corner(light_id, ref_corner, second_corner):
    '''Calculates a lights coordinates in reference to a corner'''
    distance_to_ref = distances[ref_corner][light_id]
    distance_to_adj1 = distances[second_corner][light_id]
    light_x = (distance_to_ref - distance_to_adj1 + corner_to_corner_distance)/2
    light_y = distance_to_ref - light_x
    return light_x, light_y

# The light with ID 1 goes at coordinates 47,30. 
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.

# find the corner combination and adjustment that works for all 3 reference point coordinates and recalculate the coordinates 
for ref_corner in field_corners:
    for second_corner in field_corners:
        if distances[ref_corner][second_corner] != corner_to_corner_distance:
            continue
        
        x1, y1 = calculate_coordinates_to_ref_corner('1', ref_corner, second_corner)
        x2, y2 = calculate_coordinates_to_ref_corner('2', ref_corner, second_corner)
        x3, y3 = calculate_coordinates_to_ref_corner('3', ref_corner, second_corner)
        
        x_adjust = 47 - x1
        y_adjust = 30 - y1
        
        x2_adjusted = x2 + x_adjust
        y2_adjusted = y2 + y_adjust
        
        x3_adjusted = x3 + x_adjust
        y3_adjusted = y3 + y_adjust
        
        if x2_adjusted == 29 and y2_adjusted == 59 and x3_adjusted == 56 and y3_adjusted ==35:
            x2026, y2026 = calculate_coordinates_to_ref_corner('2026', ref_corner, second_corner)
            
            x2026_adjusted = x2026 + x_adjust
            y2026_adjusted = y2026 + y_adjust
            
            print(f'X: {x2026_adjusted}; Y: {y2026_adjusted}')