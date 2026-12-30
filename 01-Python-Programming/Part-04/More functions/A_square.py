def line(number, string):
    if string == "":
        print("*" * number)
    else:
        print(string[0] * number)

def square(size, character):
    for i in range(size):
        line(size, character)

if __name__ == "__main__":
    square(5, "*")
    print()
    square(3, "o")
