def line(length, string):
    if string == "":
        print("*" * length)
    else:
        print(string[0] * length)

def square_of_hashes(size):
    for i in range(size):
        line(size, "#")

if __name__ == "__main__":
    square_of_hashes(5)
    print()
    square_of_hashes(3)