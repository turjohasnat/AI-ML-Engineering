word = input("Please type in a word: ")
character = input("Please type in a character: ")

if word.find(character) != -1:
    new_word = ""
    i = 0

    while i < len(word):
        if word[i] == character:
            if i + 2 < len(word):
                new_word = word[i] + word[i+1] + word[i+2]
                print(new_word)
        i += 1