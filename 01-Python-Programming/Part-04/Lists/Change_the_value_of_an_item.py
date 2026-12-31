my_list = [1, 2, 3, 4, 5]

length = len(my_list)

while True:
    index = int(input("Index: "))

    if index == -1:
        break

    value = int(input("New value: "))

    my_list.pop(index)
    my_list.insert(index, value)
    print(my_list)
