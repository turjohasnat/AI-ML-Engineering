items = int(input("How many items: "))

item_list = []
i = 1

while items > 0:
    item = int(input(f"Item {i}: "))
    item_list.append(item)

    i += 1
    items -= 1

print(item_list)
