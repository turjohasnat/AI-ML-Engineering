fahrenheit = int(input("Please type in a temperature (F): "))

degrees = float((fahrenheit - 32) * (5 / 9))
print(fahrenheit, "degrees Fahrenheit equals", degrees, "degrees Celsius")

if degrees < 0:
    print("Brr! It's cold in here!")