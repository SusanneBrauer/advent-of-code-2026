from collections import deque
# available buttons [0->9] [5] [1->9] [oct] [*7] [bksp] [7] [*9] [/3]


# button functions
def appendDigit(on_display:str, input_number:int) -> str:
    '''Appends a specific number to the display and returns new display content. When the the display show 0 changes 0 to specified number.'''
    if on_display == '0':
        on_display = str(input_number)
    else:
        on_display += str(input_number)
    return on_display

def multiplyByNUmber(on_display:str, input_number:int) -> str:
    '''Multiplies displayed number by a specific number and returns new display content.'''
    on_display = str(int(on_display) * input_number)
    return on_display

def divideByNumber(on_display:str, input_number:int) -> str:
    '''Divides displayed number by a specific number and returns new display content.'''
    on_display = str(int(int(on_display)/input_number))
    return on_display

def changeAToB(on_display:str, input_number_a:int, input_number_b:int) -> str:
    '''Changes all occurrences of number A into number B and returns new display content.'''
    on_display = on_display.replace(str(input_number_a), str(input_number_b))
    return on_display

def append5(on_display:str) -> str:
    '''Appends 5 to the display and returns new display content. When the the display show 0 changes 0 to 5.'''
    on_display = appendDigit(on_display, 5)
    return on_display

def append7(on_display:str) -> str:
    '''Appends 7 to the display and returns new display content. When the the display show 0 changes 0 to 7.'''
    on_display = appendDigit(on_display, 7)
    return on_display

def multiplyBy7(on_display:str) -> str:
    '''Multiplies displayed number by 7 and returns new display content.'''
    on_display = multiplyByNUmber(on_display, 7)
    return on_display

def multiplyBy9(on_display:str) -> str:
    '''Multiplies displayed number by 9 and returns new display content.'''
    on_display = multiplyByNUmber(on_display, 9)
    return on_display

def divideBy3(on_display:str) ->str:
    '''Divides displayed number by 3 and returns new display content.'''
    on_display = divideByNumber(on_display, 3)
    return on_display

def change0To9(on_display:str) -> str:
    '''Changes all occurrences of 0 into 9 and returns new display content.'''
    on_display = changeAToB(on_display, 0, 9)
    return on_display

def change1To9(on_display:str) -> str:
    '''Changes all occurrences of 1 into 9 and returns new display content.'''
    on_display = changeAToB(on_display, 1, 9)
    return on_display

def octalise(on_display:str) -> str:
    '''Replaces display value with digits of it octal representation and returns new display content.'''
    octa_display = oct(int(on_display))
    on_display = octa_display[2:]
    return on_display

def backspace(on_display:str) -> str:
    '''Removes rightmost digit on display. When there is only one digit changes the digit to 0. Returns new display content.'''
    if len(on_display) == 1:
        on_display = '0'
    else:
        on_display = on_display[:-1]
    return on_display

def buttonPress(on_display:str, button:str) -> str:
    '''executes display modification based on button press and returns new display content.'''
    match button:
        case '0->9':
            on_display = change0To9(on_display)
        case '5':
            on_display = append5(on_display)
        case '1->9':
            on_display = change1To9(on_display)
        case 'oct':
            on_display = octalise(on_display)
        case '*7':
            on_display = multiplyBy7(on_display)
        case 'bksp':
            on_display = backspace(on_display)
        case '7':
            on_display = append7(on_display)
        case '*9':
            on_display = multiplyBy9(on_display)
        case '/3':
            on_display = divideBy3(on_display)
    return on_display

# list all buttons
available_buttons = ('0->9', '5', '1->9', 'oct', '*7', 'bksp', '7', '*9', '/3')
# available_buttons = ('5' )

# initialise set of possible numbers (a set since only distinct number should be considered)
possible_numbers = set([0])

# list of numbers to test from

# when the display only displays four digits it can only display numbers between 0 and 9,999
# Start at 0.
# create queue test numbers
investigation_numbers = deque([0])
# while there are numbers in the queue
while investigation_numbers:
    # remove number from investigation list when it's considered
    number = investigation_numbers[0]
    investigation_numbers.popleft()
    new_numbers = []
    # Try every button.
    for button in available_buttons:
        new_number = buttonPress(str(number), button)
        # ad the new number if it is 4 digits or less
        if len(new_number) <= 4:
            new_numbers.append(int(new_number))
    # Record every new display value. Add new values to investigation queue
    for outcome in new_numbers:
        if outcome not in possible_numbers:
            investigation_numbers.append(outcome)
            possible_numbers.add(outcome)

#sum up all numbers in the set
print(sum(possible_numbers))