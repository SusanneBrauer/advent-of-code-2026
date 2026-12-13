from collections import deque

with open('day07/input.txt','r') as input_file:
    imported_instructions = input_file.readlines()

instructions=[]
for instruction in imported_instructions:
    if imported_instructions.index(instruction) == len(imported_instructions)-1:
        instructions.append(instruction.split())
    else:
        instructions.append(instruction[:-1].split())

# break down instructions by string patterns
instructions_breakdown = {}

# 'A' 'is' 'at' 'X,Y' - Key string: 'is at' | Current point: [0] | Coordinates [3]
# 'B' 'is' '+/-x,+/-y' 'form' 'A' - Key string: 'from' | Current point: [0] | Ref. point [4] | distance [2]
# 'C' 'is' 'between' 'A' 'and' 'B' - Key string: 'between' | Current point [0] | Ref. point 1 [3] | Ref. point 2 [5]

for instruction in instructions:
    if 'is' and 'at' in instruction:
        instructions_breakdown[instruction[0]] = ['at', instruction[3]]
    elif 'from' in instruction:
        instructions_breakdown[instruction[0]] = ['from', instruction[4], instruction[2]]
    elif 'between' in instruction:
        instructions_breakdown[instruction[0]] = ['between', instruction[3], instruction[5]]

points = {}

# define functions based on the types of instruction
def pointIsAt(point:str, coordinates:str) -> None: 
    '''Define a points coordinates as per 'at' instruction'''
    x_coordinate = int(coordinates.split(',')[0])
    y_coordinate = int(coordinates.split(',')[1])
    points[point] = {'X': x_coordinate, 'Y': y_coordinate}

def pointIsFrom(point:str, reference_point:str, deltas:str) -> None:
    '''Define a points coordinates based on its distance from a reference point'''
    ref_X = points[reference_point]['X']
    ref_Y = points[reference_point]['Y']
    delta_x, delta_y = map(int, deltas.split(","))
    x_coordinate = ref_X + delta_x
    y_coordinates = ref_Y + delta_y
    points[point] = {'X': x_coordinate,'Y': y_coordinates}

def pointIsBetween(point:str, ref_point1:str, ref_point2:str) -> None:
    '''Define a points coordinates that is exactly half way between 2 reference points'''
    ref1_X = points[ref_point1]['X']
    ref1_Y = points[ref_point1]['Y']
    ref2_X = points[ref_point2]['X']
    ref2_Y = points[ref_point2]['Y']
    delta_x = (ref1_X - ref2_X)//2
    delta_y = (ref1_Y - ref2_Y)//2
    x_coordinate = ref1_X - delta_x
    y_coordinate = ref1_Y - delta_y
    points[point] = {'X': x_coordinate, 'Y': y_coordinate}

# queue starting from the shovel
unknown_points = deque(['SHOVEL'])

while unknown_points:
    # get the instruction for the the point in the front of the queue
    current_point = unknown_points.popleft()
    instruction = instructions_breakdown[current_point]
    # check the kind of instruction and if we already know all the inputs for it
    # if inputs are missing add them to unknown points if they are not already in the points list
    # if instruction can't be resolved requeue element in unknown_points
    if instruction[0] == 'at':
        pointIsAt(current_point, instruction[1])
    elif instruction[0] == 'from':
        if instruction[1] in points:
            pointIsFrom(current_point, instruction[1], instruction[2])
        else:
            unknown_points.append(instruction[1])
            unknown_points.append(current_point)
    elif instruction[0] == 'between':
        if instruction[1] in points and instruction[2] in points:
            pointIsBetween(current_point, instruction[1], instruction[2])
        else:
            if instruction[1] not in points:
                unknown_points.append(instruction[1])
            if instruction[2] not in points:
                unknown_points.append(instruction[2])
            unknown_points.append(current_point)

print(points['SHOVEL'])