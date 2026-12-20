number_1 = int(input("Number 1: "))
number_2 = int(input("Number 2: "))
Operation = str(input("Operation: "))

if Operation == "add":
    add = number_1 + number_2
    print(number_1, "+", number_2 ,"=", add)

if Operation == "multiply":
    multiply = number_1 * number_2
    print(number_1, "*", number_2, "=", multiply)

if Operation == "subtract":
    subtract = number_1 - number_2
    print(number_1, "-", number_2, "=", subtract)