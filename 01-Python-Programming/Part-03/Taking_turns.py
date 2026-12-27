number = int(input("Please type in a number: "))

i = 1
j = number

flag = True
while number > 0:
    if flag == True:
        print(i)
        i += 1
        number -= 1
        flag = False
    else:
        print(j)
        j -= 1
        number -= 1
        flag = True
