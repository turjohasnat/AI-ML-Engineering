def chessboard(length):
    for i in range(length):
        for j in range(length):
            if (i + j) % 2 == 0:
                print("1", end="")
            else:
                print("0", end="")
        print()

if __name__ == "__main__":
    chessboard(3)
    print()
    chessboard(6)