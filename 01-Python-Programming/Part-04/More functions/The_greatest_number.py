def greatest_number(number_1, number_2, number_3):
    if number_1 >= number_2:
        if number_1 >= number_3:
            max_number = number_1
        else:
            max_number = number_3
    else:
        if number_2 >= number_3:
            max_number = number_2
        else:
            max_number = number_3

    return max_number

if __name__ == "__main__":
    greatest = greatest_number(5, 4, 8)
    print(greatest)
