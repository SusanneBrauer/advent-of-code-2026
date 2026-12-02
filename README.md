# Advent of Code 2026
## Introduction
In order to practise my Python skills I decided to do the **Advent of Code challenge**. I hope it'll help me to get more Python concepts into my muscle memory as well as encounter new ones. Most of all I look forward to solving questions whilst "thinking in Python".

If you want to know more about the **Advent of Code challenge** or participate yourself you can find them [here](https://adventofcode.com/).

## Status
- [x] [Day 1 - 1](#day1)
- [x] [Day 1 - 2](#day1)
- [x] [Day 2 - 1](#day2)
- [x] [Day 2 - 2](#day2)
- [ ] Day 3 - 1
- [ ] Day 3 - 2
- [ ] Day 4 - 1
- [ ] Day 4 - 2
- [ ] Day 5 - 1
- [ ] Day 5 - 2
- [ ] Day 6 - 1
- [ ] Day 6 - 2
- [ ] Day 7 - 1
- [ ] Day 7 - 2
- [ ] Day 8 - 1
- [ ] Day 8 - 2
- [ ] Day 9 - 1
- [ ] Day 9 - 2
- [ ] Day 10 - 1
- [ ] Day 10 - 2
- [ ] Day 11 - 1
- [ ] Day 11 - 2
- [ ] Day 12 - 1
- [ ] Day 12 - 2

## Day 1 <a id="day1"></a>
### Task
1. Given a list of numbers find the 3 numbers that occur the most and multiply them
1. From that list find the 3 least appearing numbers and multiply them

[instructions text](day01/description.txt)

### Solution Part 1
#### Loading and preparing input
First of all I just copied my list and saved it as a csv-file. It was when pretty straight forward importing it and getting it into a list. I did notice the list was a list of list rather than a list of string or integers. Even with only one column, `csv.reader` gave me rows like `['42']`,so I flattened the list taking the first item from each row and converting it to an integer.
#### Counting occurrences
I used `set(input_list)` to get the unique IDs, then counted how often each one appeared in the **original** list. Then I saved the number of occurrences in a dictionary with the ID as key and the counts as values.
#### Sorting numbers by their occurrence
The dictionary containing the counts I then sorted in descending order. To do that I will use `sorted()` on the items of the dictionary of the counts I created. to get the items I used `items()`. At first I thought I’d turn the sorted pairs back into a dictionary. Then I realised I wanted to look up the IDs by their position in the list, so I kept the list of tuples that `sorted()` gave me. The bit I was particularly proud of was using `key=lambda item: item[1]`. Each pair was `(ID, count)`, so `item[1]` told Python to sort by the count, and `reverse=True` put the most frequent IDs first. The concept of `lambda` to store an expression was something I was originally somewhat confused by so it felt good to reach for it myself here and solidify my understanding of it. 
#### Picking and multiplying the numbers that occur the most
With the sorted list I could simply pick the first 3 elements of the list with their indices. I took the ID from each of the first three pairs and multiplied those IDs together.
### Solution Part 2
Instead of resorting the values I just used negative indices to access the list items from the end of the list and multiplied them for the final result of part 2.

[Solution Day 1](day01/solution.py)

## Day 2 <a id="day2"></a>
### Task
1. Based on a waypoint order and a route along them always going forward, calculate the number of steps for a given route.
1. Rearrange the instructions so that at each step the robot takes the longest move still available.

[instruction text](day02/description.txt)

### Solution Part 1
For this challenge the code itself is not overly complex. The most important part was to work out the rules to calculate number steps of the robot. I got the notion to use the indices very quickly. I knew I could loop through the program one character at a time because Python strings are iterable. I used each colour’s index in the waypoint pattern to work out how far the robot moved.Through reviewing the description text and the available samples I worked out three different cases to consider. The key is keeping i mind the robot will only move in one direction in the pattern a bit like a circling a board game and the "program" just tells it where to stop. The 3 cases that gives me are:
- either the robot needs to go to a way point later on in the pattern: `steps = current_location_index - previous_location_index`
- wrap around and go to the same waypoint: `steps = length of pattern`
- ap around and go to and go to away point earlier in the pattern: `steps = length of pattern - previous_location_index + current_location_index`

From there it was just looping through the program string character by character and adding the steps together based on the 3 cases. Important there was to remember the character the robot has just gone to before re-looping. In the puzzles the robot always starts at the red position(r), so the first `previous _location` before the first loop can be set as red.

### Solution Part 2

Once I’d worked out the three cases in part 1, I realised I could use them again here. If the robot is on red, another red instruction takes it a full six steps. The next best choice is violet. It’s one place behind red in the pattern, so the robot has to travel five steps forwards to reach it.

That gave me the order to use. Starting at red and based on the give pattern of `red(r) - orange(o) - yellow(y) - green(g) - blue(b) - violet(v)`, I could group the instructions as `r → v → b → g → y → o` and skip any colours I didn’t have.

Once this was clear I only needed to count the occurrences of each waypoint in the given route and re-arrange them in the correct order established above. I used a dictionary to store the available number of each way point in the route. That then allowed me to rebuild the string, using string concatenation, with the same number of stops arranged to create the maximum number of steps.

To reuse the distance/steps calculation from part 1, I just packed the calculation I created into a function to reuse it.

[Solution Day 2](day02/solution.py)