input_string = str(input("Please type in a string: "))

new_string = ""
string_length = len(input_string)

i = string_length - 1
while string_length > 0:
    new_string = input_string[i] + new_string

    i = i - 1
    string_length -= 1

    print(new_string)
 