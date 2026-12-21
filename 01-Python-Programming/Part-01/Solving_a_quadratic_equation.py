from math import sqrt

a = int(input("Value of a: "))
b = int(input("Value of b: "))
c = int(input("Value of c: "))

x1 = float((-b + sqrt((b * b) - (4 * a * c)))/(2 * a))
x2 = float((-b - sqrt((b * b) - (4 * a * c)))/(2 * a))

print("The roots are", x1 , "and" , x2)