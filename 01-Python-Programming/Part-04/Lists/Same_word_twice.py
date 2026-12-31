word_list = []

while True:
    word = str(input("Word: "))

    if word in word_list:
        break

    word_list.append(word)

print("You typed in", len(word_list), "different words")
