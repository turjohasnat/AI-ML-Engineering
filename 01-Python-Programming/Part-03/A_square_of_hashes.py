def hash_square(length):
    for i in range(length):
        for j in range(length):
            print("#", end="")
        print()

if __name__ == "__main__":
    hash_square(3)
    print()
    hash_square(5)