def range_of_list(my_list):
    greatest = max(my_list)
    smallest = min(my_list)
    sum = greatest - smallest
    return sum

if __name__ == "__main__":
    my_list = [1, 2, 3, 4, 5]
    result = range_of_list(my_list)
    print("The range of the list is", result)
