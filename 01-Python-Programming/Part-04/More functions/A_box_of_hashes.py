def line(length, string):
    if string == "":
        print("*" * length)
    else:
        print(string[0] * length)


def box_of_hashes(height):
    for i in range(height):
        line(10, "#")


if __name__ == "__main__":
    box_of_hashes(5)
    print()
    box_of_hashes(2)
