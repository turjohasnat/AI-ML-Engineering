string = str(input("Please type in a string: "))
sub_string = str(input("Please type in a substring: "))

first = string.find(sub_string)

if first != -1:
    second = string.find(sub_string, first + len(sub_string))

    if second != -1:
        print(f"The second occurrence of the substring is at index {second}.")
    else:
        print("The substring does not occur twice in the string.")

else:
    print("The substring does not occur twice in the string.")