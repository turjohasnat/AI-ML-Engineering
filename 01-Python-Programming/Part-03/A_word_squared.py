def squared(string, length):
    index = 0
    for i in range(length):
        for j in range(length):
            print(string[index % len(string)], end="")
            index += 1
        print()

if __name__ == "__main__":
    squared("ab", 3)
    print()
    squared("aybabtu", 5)