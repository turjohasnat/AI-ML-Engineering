string = str(input("Please type in a string: "))

length = len(string)

if string[1] == string[length - 2]:
    print("The second and the second to last characters are", string[1])
else:
    print("The second and the second to last characters are different")