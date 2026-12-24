input_string = str(input("Please type in a string: "))

index = len(input_string)
while index > 0:
    print(input_string[index - 1])

    index -= 1