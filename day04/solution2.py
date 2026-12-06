import time
import csv

# star timer
start = time.time()

# load input
with open('day04/input.csv', 'r') as input_file:
    input_content = csv.reader(input_file)
    barcode_list = list(input_content)

# flatten input into list of strings
barcode_list = [barcode[0] for barcode in barcode_list]

# initialise instruction sum
total_number_of_instructions = 0

# remove line breaks of input into one barcode
barcode = ""
for small_barcode in barcode_list:
    barcode += small_barcode

# get unique non-? characters in barcode
unique_characters = set(barcode)
unique_characters.discard('?')
number_of_unique_characters = len(unique_characters)
# if there are only ? or just 1 known character only one instruction is needed
if len(unique_characters) < 2:
    instruction_number = 1
# other wise number of instructions needs to be determined
else:
    barcode_length = len(barcode)
    # need at least one instruction per colour (unique character)
    instruction_number = number_of_unique_characters
    # test ascending numbers of instruction till the minimum possible number is found
    minimum_instructions_found = False
    while not minimum_instructions_found:
        # based on the number of steps in the instruction loop determine which instruction prints which character in the barcode
        barcode_character = 0
        print_template = []
        while barcode_character < len(barcode):
            printing_instruction = barcode_character % instruction_number
            print_template.append(printing_instruction)
            barcode_character += 1
        # test if all characters created by the same instruction step can be the same based on the fixed known characters
        instruction_step = 0
        instructions_correct = True
        # find the characters that would be created by an instruction step. Step by step
        while instruction_step < instruction_number:
            # get indices of characters that are created by the instruction step
            step_matching_characters = [index for index, current_instruction in enumerate(print_template) if current_instruction == instruction_step]
            # get the characters that are at those indices
            test_characters = []
            for index in step_matching_characters:
                test_characters.append(barcode[index])
            # turn the list into a set
            test_characters = set(test_characters)
            # remove '?' form the set
            if '?' in test_characters:
                test_characters.discard('?')
            # if there is more than one character in the set the instruction don'r work as only one colour(character can be created by a step); 0 characters in the set means all spaces could be any character so the instruction still works
            if len(set(test_characters)) <= 1:
                instruction_step += 1
            else:
                instructions_correct = False
                instruction_step = instruction_number
        if instructions_correct:
            minimum_instructions_found = True
        else:
            instruction_number += 1
total_number_of_instructions += instruction_number

print(f"Total Number of Instructions: {total_number_of_instructions}")

# end  timer
end = time.time()
# display runtime
print(f"Runtime: {end - start}s")