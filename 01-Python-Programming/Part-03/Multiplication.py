number = int(input("Please type in a number: "))

i = 1
while i <= number:
    j = 1
    while j <= number:
        result = i * j
        print(i, "x", j, "=", result)
        j += 1

    i += 1
