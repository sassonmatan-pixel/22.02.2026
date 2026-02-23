"""
Question 2 – Basic math list (returns a list)
Write a function that gets two numbers a and b and returns a list in this exact order:

[a+b, a-b, a/b, a*b]

Notes:

The function returns the list
Assume b != 0 (no need to handle division by zero)
Demo (example usage)
result = basic_math_list(10, 2)
print(result)
# expected output:
# [12, 8, 5.0, 20]
"""

#def basic_math_list(a, b):
#   if b != 0
#       print (no need to handle division by zero)
#   result = set()
#   result.add = a + b
#   result.add =a - b
#   result.add =a / b
#   result.add = a * b
#   return result
#basic_math_list(a, b)

def basic_math_list(a, b):
    if b == 0:
       print ("no need to handle division by zero")
    else:
        result = []
        result.append(a + b)
        result.append(a - b)
        result.append(a / b)
        result.append(a * b)
        print (result)
basic_math_list(5,7)
