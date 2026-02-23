#control+b
#num1 = int(input("enter num1"))
#num2 = int(input("enter num2"))



def divide(num1, num2):
    if num2 == 0:
        print("cannot divide by 0")
    else:
        result = num1 / num2
        print(result)

#divide(num1 ,num2)

def even_odd(num = 0):
    if num == 0:
        print("no put number")
    elif num % 2 == 0:
        print("even number")
    else:
        print("odd number")


#num1 = int(input("enter num1"))
#even_odd(num1)


pepole_age = [ 20, 30, 31, 36, 38]
def add_age_list_pepole(pepole_age, new_age):
    if new_age > pepole_age[-1]:
        print("oldest")
    elif new_age < pepole_age[1]:
        print("youngest")
    else:
        print("between")

add_age_list_pepole(pepole_age, 36)

