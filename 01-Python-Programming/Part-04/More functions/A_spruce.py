def spruce(height):
    print("a spruce!")

    for i in range(height):
        spaces = " " * (height - 1 - i)
        stars = "*" * (2 * i + 1)
        print(spaces + stars)

    print(" " * (height - 1) + "*")

if __name__ == "__main__":
    spruce(3)
    print()
    spruce(5)
