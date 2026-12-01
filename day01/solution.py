# part 1: Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?

import csv

with open('day01/input_list.csv', 'r') as input_file:
    content = csv.reader(input_file)
    input_list = list(content)

input_list = [int(item[0]) for item in input_list]

unique_ids = list(set(input_list))

id_counts = {}

for id in unique_ids:
    id_count = input_list.count(id)
    id_counts[id] = id_count

desc_id_counts = sorted(id_counts.items(), key=lambda item: item[1], reverse=True)

id1 = desc_id_counts[0][0]
id2 = desc_id_counts[1][0]
id3 = desc_id_counts[2][0]

id_product = id1 * id2 * id3

print(f"most frequent ids: {id1}, {id2}, {id3}")
print(id_product)

# part 2: What do you get if you multiply together the three IDs which appear least often?

least_id1 = desc_id_counts[-1][0]
least_id2 = desc_id_counts[-2][0]
least_id3 = desc_id_counts[-3][0]

id_product = least_id1 * least_id2 * least_id3

print(f"least frequent ids: {least_id1}, {least_id2}, {least_id3}")
print(id_product)