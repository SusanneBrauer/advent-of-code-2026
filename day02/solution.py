waypoint_pattern = 'roygbv'

program = 'bgoorobbooorrborgovoroggvvgvrrorbgrrrrrbgbbgovbgrrgrrrrovgbrrorrgbrrbvbogvrorggbbbvbogrggvrogbbgrrvrgbggrbbvrbggbbrbgrvrvbbrbrrvvrbbbrvbrvgrgrrvgbgggrvgorrvorgrorgobgrrbrvbgvvobgorrrbrggbgogvrrbgrogvgvbbrorggrbogbvvrrrvvrbbrgrbrgobvgroggoorvororvbgbgbbobgvbrgbrrvovrrogvvrgrgrborvbrvbgrbggvobrbggvgvvrvgrrrvgvrrrgvgvrggrobvbrororvvbgbbbrrgrrrbgrrrborobrvbrrovrbrgrrborbggvvrrbvrorgobggorgrrvrgvvgoggbggbgobbvrrrbvggvrboborbgoooovbobrrrorgbovogogvvrrvvvrbbgvvvgvrvvgogbggrvrrooovoogvggrvorrbvrvgrrrgbrggrrrrbgovbgvrvvgbbrorbbrbgrggvgrvbvvbrbvrbbrgrgbrbrvvgovvbvvgbgrbrggvrrvrborvgrgggrbgvgvbboborgrogvrvrgooovbovrgvggvrrbbborbrvgbbvbrrbbrbgrbrvbgorgbbovggoggbrovgvbrvvvggrrbbrbrgvgvvobrbgrgrrgbvboorbbobbrvvvrrgrrrrogvvrvvvrvobbogrvboorbrbggvovbbbobbbrrgvvrvbobgorrrorrvrovbggroorrgbrbggggvrbrgvorrogvrbrrrvrvgbvvovgvgrgvrgvrrboobrggvgvroovrobvgbbgrgggrrrbrvrovvbgrgvogvvggvvrrvorvvgrgbvogrgrrvgbrvrrgorgorobrrgbvrgvvvrgvrvvrrrvoobo'

def calculate_distance(program: str) -> int:
    previous_index = 0 #the robot start at 'r' (red way point)
    distance = 0

    for step in program:
        # find index of step in waypoint pattern
        current_index = waypoint_pattern.index(step)
        # compare index of current step to index of previous location
        # update distance based on comparison
        # if previous = current
        if previous_index == current_index:
            # add length of waypoint pattern to distance
            distance += len(waypoint_pattern)
        # if previous < current
        elif previous_index < current_index:
            # add previous - current to distance
            distance = distance + (current_index - previous_index)
        # if previous > current
        elif previous_index > current_index:
            # add length of waypoint pattern - previous + current to distance
            distance = distance + (len(waypoint_pattern) - previous_index + current_index)
        # update previous to current for next loop
        previous_index = current_index

    print(f"Distance: {distance}")

# longest distance will always result form reversing through the pattern amongst the available program positions: all r's -> all v's -> all b's -> all g's -> all y's -> all o's

# count the occurrences of waypoints in program and store them in dictionary
available_instructions = {}

i=0
while i < len(waypoint_pattern):
    waypoint = waypoint_pattern[i]
    occurrences = program.count(waypoint)
    available_instructions[waypoint] = occurrences
    i += 1

# create rearranged string
rearranged_program = ''

i=0
while i > (-1 * len(waypoint_pattern)):
    waypoint = waypoint_pattern[i]
    rearranged_program = rearranged_program + (waypoint * available_instructions[waypoint])
    i -= 1

# calculate distances
calculate_distance(program)

calculate_distance(rearranged_program)