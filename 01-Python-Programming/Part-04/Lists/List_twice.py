list_item = []

while True:
    item = int(input("New item: "))

    if item == 0:
        break

    list_item.append(item)
    
    print("The list now:", list_item)
    print("The list in order:", sorted(list_item))

print("Bye!")
