main_password = str(input("Password: "))

while True:
    repeat_password = str(input("Repeat password: "))

    if main_password != repeat_password:
        print("They do not match!")
    else:
        print("User account created!")
        break