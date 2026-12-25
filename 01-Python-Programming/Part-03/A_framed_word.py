word = str(input("Word: "))

space = 28 - len(word)
left = space // 2
right = space - left

print("*" * 30)
print("*" + " " * left + word + right * " " + "*")
print("*" * 30)