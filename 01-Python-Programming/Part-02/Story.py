sentence = ""
check = ""

while True:
    word = str(input("Please type in a word: "))

    if word == "end":
        break

    if word == check:
        break
    else:
        sentence += word
        sentence += " "
        check = word

print(sentence)