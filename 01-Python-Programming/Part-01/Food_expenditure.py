total_meal = int(input("How many times a week do you eat at the student cafeteria? "))
price = float(input("The price of a typical student lunch? "))
groceries = float(input("How much money do you spend on groceries in a week? "))

Weekly_cost = (total_meal * price) + groceries
daily_cost = Weekly_cost / 7

print("Average food expenditure:")
print("Daily:", daily_cost, "euros")
print("Weekly:", Weekly_cost, "euros")