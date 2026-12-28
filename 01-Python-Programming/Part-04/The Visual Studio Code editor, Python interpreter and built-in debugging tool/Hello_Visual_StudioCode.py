editor = input("Editor: ")

while editor.lower() != "visual studio code":
    if editor.lower() == "word" or editor.lower() == "notepad":
        print("awful")
    else:
        print("not good")

    editor = input("Editor: ")

print("an excellent choice!")