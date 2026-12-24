limit = int(input("Limit: "))

sum = 0
i = 1

print("The consecutive sum: ", end="")
while sum < limit:
    print(i, end="")
    
    sum = sum + i

    if sum < limit:
        print(" + ", end="")
    else:
        print(" =", sum)
    
    i = i + 1