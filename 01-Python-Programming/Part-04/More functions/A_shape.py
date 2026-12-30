def line(number, string):
    if string == "":
        print("*" * number)
    else:
        print(string[0] * number)

def shape(number_1, string_1, number_2, string_2):
    for i in range(number_1):
        temp = i + 1
        line(temp, string_1)
    
    for i in range(number_2):
        line(number_1, string_2)

if __name__ == "__main__":
    shape(5, "X", 3, "*")
    print()
    shape(2, "o", 4, "+")
    print()
    shape(3, ".", 0, ",")
