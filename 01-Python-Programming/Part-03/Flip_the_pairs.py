number = int(input("Please type in a number: "))

for i in range(1, number + 1):
    if i % 2 == 0:
        print(i - 1)
    elif i == number:
        print(i)
    else:
        print(i + 1)