# Advent of Code 2026
## Introduction
In order to practise my Python skills I decided to do the **Advent of Code challenge**. I hope it'll help me to get more Python concepts into my muscle memory as well as encounter new ones. Most of all I look forward to solving questions whilst "thinking in Python".

If you want to know more about the **Advent of Code challenge** or participate yourself you can find them [here](https://adventofcode.com/).

## Status
- [x] [Day 1 - 1](#day1)
- [x] [Day 1 - 2](#day1)
- [ ] Day 2 - 1
- [ ] Day 2 - 2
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

<a id="day1"></a>

## Day 1
### Task
1. Given a list of numbers find the 3 numbers that occur the most and multiply them
1. From that list find the 3 least appearing numbers and multiply them

### Solution Part 1
#### Loading and preparing input
First of all I just copied my list and saved it as a csv-file. It was when pretty straight forward importing it and getting it into a list. I did notice the list was a list of list rather than a list of string or integers. Even with only one column, `csv.reader` gave me rows like `['42']`,so I flattened the list taking the first item from each row and converting it to an integer.
#### Counting occurrences
I used `set(input_list)` to get the unique IDs, then counted how often each one appeared in the **original** list. Then I saved the number of occurrences in a dictionary with the ID as key and the counts as values.
#### Sorting numbers by their occurrence
The dictionary containing the counts I then sorted in descending order. To do that I will use `sort()` on the items of the dictionary of the counts I created. to get the items I used `items()`. At first I thought I’d turn the sorted pairs back into a dictionary. Then I realised I wanted to look up the IDs by their position in the list, so I kept the list of tuples that `sorted()` gave me. The bit I was particularly proud of was using `key=lambda item: item[1]`. Each pair was `(ID, count)`, so `item[1]` told Python to sort by the count, and `reverse=True` put the most frequent IDs first. The concept of `lambda` to store an expression was something I was originally somewhat confused by so it felt good to reach for it myself here and solidify my understanding of it. `sort()` normally sort alphabetically (ascending) but `replace=True` reverses the sorting direction resulting in a descending list of tuples.
#### Picking and multiplying the numbers that occur the most
With the sorted list I could simply pick the first 3 elements of the list with their indices. I took the ID from each of the first three pairs and multiplied those IDs together.
### Solution Part 2
Instead of resorting the values I just used negative indices to access the list items from the end of the list and multiplied them for the final result of part 2.