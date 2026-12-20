hourly_wage = float(input("Hourly wage: "))
hourly_worked = int(input("Hours worked: "))
day = str(input("Day of the week: "))

daily_wages = hourly_wage * hourly_worked

if day == "Sunday":
    daily_wages *= 2
    print("Daily wages:", daily_wages, "euros")
else:
    print("Daily wages:", daily_wages, "euros")