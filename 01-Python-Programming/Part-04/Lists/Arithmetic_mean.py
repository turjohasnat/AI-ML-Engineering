def mean(my_list):
    length = len(my_list)
    mean = sum(my_list)/length
    return mean

if __name__ == "__main__":
    my_list = [1, 2, 3, 4, 5]
    result = mean(my_list)
    print("mean value is", result)
