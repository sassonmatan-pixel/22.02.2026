
"""
list1 = [1, 3, 5, 6, 8, 9]
def remove_odd_even(list1, even):
    if even == True:
        list1 = all(num % 2 == 0 for num in list1)
        print(list1)
    else:
        list1 = all(num % 2 == 1 for num in list1)
        print(list1)

remove_odd_even(list1, False)
"""
"""
list1 = [1, 3, 5, 6, 8, 9]
def remove_odd_even(list1, even):
    if even == True:
        for num in list1:
            if num % 2 == 0:
                list1.remove(num)
    else:
        for num in list1:
            if num % 2 == 1:
                list1.remove(num)
    print(list1)


remove_odd_even(list1, False)
"""

list1 = [1, 3, 5, 6, 8, 9]
def remove_odd_even(list1, even):
    even_list = []
    odd_list = []
    for num in list1:
        if num % 2 == 0:
            even_list.append(num)
        else:
            odd_list.append(num)
    if even == True:
        print(odd_list)
    else:
        print(even_list)


remove_odd_even(list1, False)
