def line(number, string):
    if string == "":
        print("*" * number)
    else:
        print(string[0] * number)

def triangle(size):
    for i in range(size):
        temp = i + 1
        line(temp, "#")

if __name__ == "__main__":
    triangle(6)
    print()
    triangle(3)
