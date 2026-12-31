i = 0
list_i = []

while True:
    print(f"The list is now {list_i}")
    letter = str(input("a(d)d, (r)emove or e(x)it: "))

    if letter == "d":
        i += 1
        list_i.append(i)
    elif letter == "r":
        if len(list_i) > 0:
            list_i.pop(-1)
            i -= 1
    if letter == "x":
        break

print("Bye!")
