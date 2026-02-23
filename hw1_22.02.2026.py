"""
Homework – Functions
Solve at least one question (recommended to try more)

Submit your solutions as Python code

Question 1 – Print numbers in range (no return)
Write a function that gets two int parameters: start and stop

The function should print all numbers from start to stop (inclusive)

Notes:

This function does not return a value
Use a loop (for with range) inside the function
Demo (example usage)
print_numbers(3, 7)
# expected output:
# 3
# 4
# 5
# 6
# 7
"""

# def Function
#for a in range(num1, num2)
#return a

#Function cal to Function
def range_numbers(a,b):
    for i in range(a,b+1):
        print(i)

range_numbers(3,7)