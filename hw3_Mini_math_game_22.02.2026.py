"""
✨✨ Question 3 – Bonus challenge: Mini math game -- Experts only! ✨✨


Implement a small game

The computer should:

Pick a random number between 1 and 10
Pick a random operation from: +, -, *, %
Pick another random number between 1 and 10
Print the equation and ask the user for the result
Rules:

If the user is correct, print Correct!
Otherwise print Wrong.. the answer was ___
Your task
You will get the main code below

Your job is to complete the missing functions:

get_random_between_1_10()
get_random_operation()
calc_result(num1, oper, num2)
Main code (DO NOT CHANGE)
num1 = get_random_between_1_10()
oper = get_random_operation()
num2 = get_random_between_1_10()
result = calc_result(num1, oper, num2)

print(f"{num1} {oper} {num2} = ?")
user_result = int(input('whats the result? '))

if result == user_result:
    print('Correct!')
else:
    print(f"Wrong.. the answer was {result}")
Starter code (complete the TODOs)
import random


def get_random_between_1_10() -> int:
    Return a random integer between 1 and 10 (inclusive).
     TODO: implement
    pass


def get_random_operation() -> str:
    Return a random operation symbol: one of '+', '-', '*', '%'
     TODO: implement
    pass


def calc_result(num1: int, oper: str, num2: int) -> int:
    Calculate and return the result of: num1 oper num2

    Supported operations: +, -, *, %

    Example:
        calc_result(7, '*', 3) -> 21

    # TODO: implement
    pass
Demo (example run)
Example 1:

8 * 4 = ?
whats the result? 32
Correct!
Example 2:

9 % 2 = ?
whats the result? 3
Wrong.. the answer was 1
"""

#def mini math game
#random number between 1 and 10
#random operation from: +, -, *, %
#another random number between 1 and 10
#user input
#if user input = result
#print corrrect
#else print Wrong.. the answer was result

def mini_math_game():
    #librery
    import random
    import re

    #functions
    def is_float_regex(s):                  #פונקצייה שבודקת אם עשרוני מהג'מאני
        pattern = r'^-?\d+(\.\d+)?$'
        return bool(re.match(pattern, s))   #רציתי קצת לשדרג את הקוד והחוויה

    #use str oper for result
    def result():
        result = None
        match oper:
            case '+':
                result = num1 + num2
                return result
            case '-':
                result = num1 - num2
                return result
            case '*':
                result = num1 * num2
                return result
            case '/':
                result = num1 / num2
                return result
    def float_input(user_input):
        # checking if float input
        while True:
            if is_float_regex(user_input):  # רציתי קצת לשדרג את הקוד והחוויה
                break
            else:
                user_input = input('enter a real number:')
        user_input = float(user_input)
        return user_input


    #The variables
    num1 = random.randint(1, 10)
    oper = random.choice(['+', '-', '*', '/'])
    num2 = random.randint(1, 10)
    calc_result = (f"{num1} {oper} {num2}")
    result = result()

    #printing The game
    print(calc_result)
    user_input = input('whats the result? ')
    user_input = float_input(user_input)

    #after the input
    if user_input == result:
        print('Correct!')
    else:
        print(f"Wrong.. the answer was {result}")


mini_math_game()