sentence = input("Please type in a sentence: ")

length = len(sentence)
i = 0

while length > 0:
    if sentence[i] != " ":
        if i == 0 or sentence[i - 1] == " ":
            print(sentence[i])

    i += 1
    length -= 1