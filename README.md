# Advent of Code 2026
## Introduction
In order to practise my Python skills I decided to do the **Advent of Code challenge**. I hope it'll help me to get more Python concepts into my muscle memory as well as encounter new ones. Most of all I look forward to solving questions whilst "thinking in Python".

If you want to know more about the **Advent of Code challenge** or participate yourself you can find them [here](https://adventofcode.com/).

## Status
- [x] [Day 1 - 1](#day1)
- [x] [Day 1 - 2](#day1)
- [x] [Day 2 - 1](#day2)
- [x] [Day 2 - 2](#day2)
- [x] [Day 3 - 1](#day3)
- [x] [Day 3 - 2](#day3)
- [x] [Day 4 - 1](#day4)
- [x] [Day 4 - 2](#day4)
- [x] [Day 5 - 1](#day5)
- [x] [Day 5 - 2](#day5)
- [x] [Day 6 - 1](#day6)
- [x] [Day 6 - 2](#day6)
- [x] [Day 7 - 1](#day-7)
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

## Day 3 <a id="day3"></a>
### Task
1. Analyze your map of all the trees in the area. How many squares does the map contain?
1. Analyze your map again. Allowing for rotated squares, how many squares does the map contain?

[instruction text](day03/description.txt)

### Solution Part 1

First step was finding all the tree positions on the map. I look for all trees on every line. To get all trees (represented bu '#'). To that end I used `enumerate`.

`tree_positions = [position for position, map_symbol in enumerate(line) if map_symbol == tree]`

`enumerate` goes through the string ( or other iterable object) and returns the item and its index as tuple. So the line above iterates through the string of the line and stores the index (in this context called position as in tree position) out of the tuple (position, map_symbol) when the symbol is '#' (representing) a tree.

From there it was time figure out the squares. Now as per basic geometry a square has for corner/sides that the same length, so I was looking for four trees that were equally far apart, so if two trees were four columns apart in the same row, I knew exactly where to look for the other two: four rows down, in those same columns. My essential idea is to find all possible tree pairs for a a line. Once I had all tree pairings for every line I went through through every pairing to get the distance between the two trees. Know ing that for a proper square I need the same position pairing in the line down the same amount of rows as the positions of the first two trees. If that corresponding pair exists I can add one to the number of squares.

This time I have 2 different files for part 1 and part 2 so I will link them separately.

[Solution Day 3 Part 1](day03/solution1.py)

### Solution Part 2

Firstly I will confess that I struggled a little working out the right way to track the rotated squares. But after some experimenting and staring at the examples I finally got my head around it.

[rotated square logic](day03/rotated_square_logic.png)

<img src="day03/rotated_square_logic.png" alt="rotated square logic" width="250" height="250" style="display: block; margin: 40px auto;">

Eventually I figured out that the squares are  now determined by L-shapes which are rotated from point to point by 90 degrees. Like with Part one I first looked where all the trees are and save their position in a `(row, column)` tuple that is added to the list of trees. I wanted to have all trees in on list rather than having a list per line so that we can move around the map easily.

With the list of trees I through all trees in the list the current tree of the loop is the 'base tree' for the square. With that 'base tree' picked we go through all other trees in order and for each tree we calculate the row and column distance between the 'base tree' and the second tree. Those two distances will give me the 'L-shape' that should build a potential square. Using the known L-shape we can when check if there are trees in the corresponding third and fourth tree positions. I also save the trees in the potential square. If all four corners, based on the rotating 'L-shape', have trees. A list with the tuples for all of its trees is save to the squares list. I then realised that I found each square twice. To check if a square was already found I need to be able to check if it is already on the list. To enable that lookup I sort the order of trees in the square with `sort()` and check if that combination trees is already on the squares list before adding it to the list.

At the end I can use `len()` on the list of squares to get the number of squares.

When I ran this on the large map, it took a while. I kept asking the same question for the third and fourth corners: “Is there a tree at this position?” If the position was empty, Python had to go through my whole list of trees to find that out. I tried using a set for those lookups and the script ran a lot quicker. I’d mainly used sets to remove duplicates before, so it was lovely to see what a difference they could make even when my coordinates were already unique.

[Solution Day 3 Part 2](day03/solution2.py)

## Day 4 <a id="day4"></a>
### Task

1. Figure out the fewest number of instructions required to reprint each barcode in the list. What is the total number of required instructions?
1. What is the fewest number of instructions required to reprint the single giant barcode?

[instruction text](day04/description.txt)

### Solution Part 1
As a bit of a theme the first and most important and maybe most fun part was figuring out the logic for todays puzzle. Out of the examples the [description](day04/description.txt) I found the most complex was `o??v???y`. The first as most straight forward rule I can set is that I need at least the same amount of instructions as there are unique character/colours (going forward I will refer to the barcode elements as characters even thought the premisses says they are colours but it is just easier for me to look at them as characters), as an instruction step can only print one unique character at a time.

After that the question is to come up with general way to figure out the minimum number of instructions needed to create a loop to create the barcode regardless of the characters and the order that are required. The principle is to check for to check which index of the barcode is created by which instruction step and to ensure they are either the same character or a question mark (question marks can be any character so they work like a sild card). I started with the smallest needed number, the number of unique character other than `?`as explained earlier, and increased the number of steps until there were no conflicts. The principal is shown in the image below on the `o??v???y`.

<img src="day04/logic_example.png" alt="logic example" height="150" style="display: block; margin: 40px auto;">

Now for how that translates into python. After loading the input form its `csv` and turning it into a list of strings, I initialise the the instruction count at 0. I have to do the same process for all the barcodes on the list so I set up a loop. AS per the logic I worked out I first looked how many unique characters are in it by turning the barcode into a set and removing the `?` before checking how long the set is with `len()`.

With a `if` conditional we can set the number of instruction to add to the total to 1 other wise it will go into the logic loop I worked out on paper. I worked with `while not` here to to keep go through loop lengths until I confirm we found the right one and tell the loop using the `minimum_instruction_found`. I now first map which printing instruction is creating which character index of the barcode with the modulus operator `%` and store that in `print_template`.

Then there is a loop to test if all indices created by one step have either the same character or a `?` in them. For that purpose I use enumerate() to go through the `print_template` and get the indices that belong to that step. I then grab the characters from those indices. To evaluate if the letters are the same I use the set again as a set for the same character will only consist of that one character, therefore I turn the list of characters into a set and make sure to remove the `?` that might be in there before checking if the set is either empty (so all indices hold question marks) or if it has only one element (so the characters on the indices are the same). This is repeated for each instruction step and as soon as one of them has conflicting characters the run through stop and note the instruction steps did not work out with setting `instructions_correct` to `False`. To finish the loop early I set the instruction step to the number of step for the loop. Finally there is just the decision if the minimum number of instruction was found, so the loop for this barcode can end and the script moves on to the next one after adding the instructions number to total, or if it was not found so the loop for this barcode continues with number of instructions increased by one.

[Solution Day 4 Part 1](day04/solution1.py)

### Solution Part 2
The second part just required some small modification this time. to create the giant barcode I just had to concatenate mmy barcodes into one. This meant I could remove the loop through the list of barcodes everything else works the same so it does nto need to be changed. In hindsight I think I could have removed the total as there really is only on number. (this is captured in `solution2.py`)

After running the script for the large barcode I noticed it took a bit longer to run so I looked into what I could change to make it a bit faster without changing the overall process. I came across slicing as that has the ability to step through an iterative object in consistent steps. Normally it has the format `[start : end : step]` as I wanted it to step through the whole string I left the end blank making it `instruction_step :: instruction_number` (`[start :: step]`). I the also add some time capture to see how long each version ran and on my test runs I had tha original solution running  in 7.25 seconds and the slice version in 5.03 seconds, so the slicing version run 2.22 seconds faster that is 30.62% improvement on the original script. Nice! (this solution is captured in `solution_upgraded.py`)

[Solution Day 4 Part 2 - original](day04/solution2.py)  
[Solution Day4 Part 2 - slicing improvement](day04/solution2_upgarded.py)

## Day 5 <a id="day5"></a>
### Task
1. For a given set of buttons, what is the sum of every number reachable in at most three button presses?
1. What is the sum of every number reachable in any number of button presses with a four-digit display?

[instruction text](day05/description.txt)

### Solution Part 1
I started by thinking about what each button actually does to the display. I kept the display value as a string because appending a digit, replacing digits and taking the last digit off are all quite natural that way. When a button needed to do some maths, I converted the value to an integer and changed it back afterwards. I created a function for each button so I could easily reuse them. I started with general functions that could come up with different numbers like appending and multiplying. I could then just reuse the general function with the required number. And to avoid re-writing the same if statements several times I decided to create a function for the button execution with a `match...case` which was super easy using the button functions.

With only three presses to consider, I could try every three-button sequence from 0, executing the required operations and put the results in a set to capture the unique outcomes. What about numbers I could reach in fewer presses? Pressing [bksp] on 0 leaves it at 0, so those were covered too.

[Solution Day 5 Part 1](day05/solution1.py)

### Solution Part 2
“Any number of button presses” had me staring at this one for a bit. 😄 What made it click was the four-digit limit. There are only 10,000 numbers the screen can show, and if I’ve already tried every button from `9`, getting back to `9` by a different route gives me nothing new to try.

I started at `0` and tried every button. Whenever I found a number that fitted on the display and I hadn’t seen before, I added it to my set and queued it up for its own turn. At this point my queue was a list and I tried looping through it with `for number in investigation_numbers`. The principle was meant to work as in the picture below( with a smaller spoiler as to what I had to change).

<img src="day05/queue_loop.png" alt="logic example" height="330" style="display: block; margin: 40px auto;">

My first attempt gave me a sum that was too low. I was finding numbers and then skipping their turn! Each time I removed the current number from the list, the remaining numbers shifted one place to the left. My `for` loop still moved on to the next index, so it skipped the number that had just moved into its place.

This is where I discovered `deque` (a double-ended queue) and `popleft()`. I could take the next number off the front and add newly discovered numbers at the back. I tried keeping my `for` loop and got a RuntimeError as soon as it tried to move on. Turns out a deque iterator detects when I add or remove items mid-loop. Switching to `while investigation_numbers` made the code read pretty much like it does in my head. Still got a number waiting? Grab it and try every button. Queue empty? Then I’m done. 😊

[Solution Day 5 Part 2](day05/solution2.py)

## Day 6 <a id="day6"></a>
### Task
1. Analyze the wire connections of square field of lights described in the instruction manual. What is the ID of the light which is exactly in the middle of the grid?
1. Align field to set reference points. Once the lighting system is correctly positioned, what are the coordinates of the light with ID 2026?

[instruction text](day06/description.txt)

### Solution Part 1
The beginning of this solution is the field shape itself: a square. For a square the centre point is equally far apart from the sides.

I approached this a bit like jigsaw puzzle and first sorted all the lights on the field into "categories". Lights with only two connections are corners, lights with three connections are edges and the ones with 4 are somewhere in the inner area. To use the idea based on distance to the side, I decided to construct one side of the square. To achieve that I took some of the corners and one of its connection. I could then check the connection for the light. Out of the 3 connection one was the previous light, one would have to be a centre light and one would be another edge light, to find the next light I could check which of the 2 unused connections were also edge or side lights. I stored all lights for the same side in a list. I did this until the next connection was another corner. 

Once the side was constructed I know the length of the side, which gave me the index for the light that is where the centre line would intersect with the side, the midpoint of that side. The side length also told me the distance (number of lights) between the side and centre point. Next up I had to find the lights leading to the centre until I got to centre one. but with inner lights having 4 connections I had to find a way to make sure I could pick the correct connection to get to the centre. 

So to keep choosing lights in the correct direction, I followed the midline with the two adjacent lines, so the lines could keep ech other parallel and I would always know which connection leads to the centre. The principle is shown in the picture below. It probably was not quite the easiest way to solve this riddle but it was way I thought of first. But when you ask a dimensional engineer a spatial question this was bound to be the way that ends.

<img src="day06/centre_line_construction.png" alt="logic example" height="200" style="display: block; margin: 40px auto;">

[Solution Day 6 Part 1](day06/solution1.py)

### Solution Part 1 BFS-approach
Since I had a feeling that there was probably an easier way to get this solved, I gave my code to my charming AI assistant asking it if there was an easier or more elegant way to solve this riddle. And It gave me the prompt to check *Breadth-First Search (BFS)*. So I read about graphs and encountered my new friend deque again. I learned that I could use the queue to make my way along all possible connections go from one corner light to all other lights. Still based on the geometry the centre had to be the same distance away from all corners. I calculated the distances from two adjacent corners and found the light whose distance from both corners was equal to the distance between the corners. To make the BFS mechanic reusable I put it into a function.

[Solution Day 6 Part 1 BFS approach](day06/solution1BFS.py)

### Solution Part 2
For this part I continued with the BFS approach I ultimately learned from part 1. The important part is to understand the connection between the graph distance and the coordinates. This will require the distance of the light to two adjacent corners, using the BFS function I created before. It was also important to understand what rotation meant here. To create the rotation I circled through the 8 possible corner combinations, until I found two adjacent corners that let me aline the 3 given reference points with the same adjustment. That adjustment for X and Y I could ultimately use to adjust the coordinates for the requested light. I could get the graphs for each corner with the BFS function before looping through the corner combinations so I only need to run th BFS once per croner rather than repeatedly.

[Solution Day 6 Part 2](day06/solution2.py)

## Day 7 <a id="day7"></a>
### Task
1. What are the coordinates of the SHOVEL? (Based on a list of instructions.)

[instruction text](day07/description.txt)

### Solution Part 1
The solution for this one came to me quite naturally. I started with taking the instructions `txt` and imported and reformated it into a list of strings.
Now I had a look at the types of instructions and found that there were essentially three different types of instructions that had the same pattern across the same type:

1. a point is AT as set of coordinates (keyword: 'at')
2. a points is an x and y distance FROM another point (keyword: 'from') 
3. a points is BETWEEN two points (this was defined as exactly half way between those 2 points) (keyword: 'between')

To easily access specific parts of each instruction I slipt the line into a list strings. and lopped over each line to keep the relevant parts of the instruction and the key word identifying the type of instruction. form there I composed a function for each type of instruction.

With the ground rules established and the information from the description, that not all instruction were related to the `shovel`, I wanted to start from the `shovel` instruction work my way to fill in the unknows as they came up untill I get the shovel position in X/Y coordinates. The principle is shown in the picture below, based on the example.

<img src="day07/logic_loop.png" alt="logic example" height="250" style="display: block; margin: 40px auto;">

To execute this I reached for `deque` to keep looping through unknows I had to resolve. Any instruction that could be resolved had their coordinates add to the `points` list, while anything that can not be resolved is add to the queue. until the ques is empty. Then I could just get the coordinates for the `SHOVEL`.

[Solution Day 7 Part 1](day07/solution1.py)