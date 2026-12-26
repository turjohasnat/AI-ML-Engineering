while True:
    number = int(input("Please type in a number: "))

    if number < 1:
        print("Thanks and bye!")
        break

    temp_num = number
    result = 1

    while temp_num > 0:
        result *= temp_num
        temp_num -= 1

    print("The factorial of the number", number, "is", result)

    