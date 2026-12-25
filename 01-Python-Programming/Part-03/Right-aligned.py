input_string = str(input("Please type in a string: "))

length = 20 - len(input_string)
print("*" * length + input_string)