year = int(input("Year: "))

next_year = year

while True:
    next_year += 1

    if next_year % 100 == 0 and next_year % 400 == 0:
        break
    elif next_year % 100 != 0 and next_year % 4 == 0:
        break

print("The next leap year after", year, "is", next_year)