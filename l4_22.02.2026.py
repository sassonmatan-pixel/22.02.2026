"""
def biggest(a: int, b: int, c: int) -> int:

    function biggest returns the biggest of 3 numbers
    :param a: number 1
    :param b: number 2
    :param c: number 3
    :return: the biggest number of a, b, c

    pass

# 5, -2, 30

def smallest(a: int, b: int, c: int) -> int:

    function smallest returns the smallest of 3 numbers
    :param a: number 1
    :param b: number 2
    :param c: number 3
    :return: the smallest number of a, b, c

    pass

# 5, -2, 30
"""

a = 9
b = 5
c = 4
def biggest(a: int, b: int, c: int) -> int:
    """
    function biggest returns the biggest of 3 numbers
    :param a:
    :param b:
    :param c:
    :return:
    """
    return max(a, b, c)
print(biggest(a, b, c))

def smallest(a: int, b: int, c: int) -> int:
    return min(a, b, c)
print(smallest(a, b, c))


"""
def get_grade_value(grade: int) -> str:
    
    :param grade: grade between 1-100
    :return: 0-40 return "fail", 40-60 return "need improvement" 60-80 return "not bad" 80-100 return "very good!"

"""

grade = int(input("enter a grade"))
def get_grade_value() -> str:
    if 80 <= grade <= 100:
        return "very good!"
    elif 60 <= grade < 80:
        return "not bad"
    elif 40 <= grade < 60:
        return "need improvement"
    else:
        return "fail"

print(get_grade_value())


"""
def calc_statistics(grades: list, oper: str) -> int:
    
    get a list and operation, returns the operation result
    :param grades: list of grades
    :param oper: "max" or "min" or "len" or "avg"
    :return: the result of the operation on the list
    
    pass
# i.e
calc_statistics ([40, 50, 60], "maximum")  # 60
calc_statistics ([40, 50, 60], "minimun")  # 40
calc_statistics ([40, 50, 60], "length")  # 3
calc_statistics ([40, 50, 60], "sum")  # 150
calc_statistics ([40, 50, 60], "average")  # 50
"""
list = [40, 50, 60]
def calc_statistics(list, oper) -> int:
    if oper == "maximum":
        return max(list)
    elif oper == "minimum":
        return min(list)
    elif oper == "length":
        return len(list)
    elif oper == "sum":
        return sum(list)
    elif oper == "average":
        return sum(list) / len(list)

print(calc_statistics(list, "maximum"))
print(calc_statistics(list, "minimum"))
print(calc_statistics(list, "length"))
print(calc_statistics(list, "sum"))
print(calc_statistics(list, "average"))