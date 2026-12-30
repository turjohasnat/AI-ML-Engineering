def same_chars(word, position_1, position_2):
    if position_1 < 0 or position_2 < 0 or position_1 >= len(word) or position_2 >= len(word):
        return False

    return word[position_1] == word[position_2]

if __name__ == "__main__":
    print(same_chars("programmer", 6, 7))
    print(same_chars("programmer", 0, 4))
    print(same_chars("programmer", 0, 12))
