while True:
    input_string = str(input("Please type in a string: "))

    if input_string == "":
        break

    length = len(input_string)

    print(input_string)
    print("-" * length)