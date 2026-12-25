input_string = str(input("Please type in a string: "))

length = len(input_string)
new_str = ""
i = 0

while length > 0:
    new_str += input_string[i]

    print(new_str)

    i += 1
    length -= 1