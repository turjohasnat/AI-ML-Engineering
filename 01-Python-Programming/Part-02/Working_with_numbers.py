print("Please type in integer numbers. Type in 0 to finish.")

total_num = 0
sum = 0
positive_num = 0
negative_num = 0

while True:
    number = int(input("Number: "))
    
    if number == 0:
        break

    total_num += 1
    sum += number

    if number > 0:
        positive_num += 1
    
    if number < 0:
        negative_num += 1

mean = float(sum / (positive_num + negative_num))

print("... the program asks for numbers")
print("Numbers typed in", total_num)
print("The sum of the numbers is", sum)
print("The mean of the numbers is", mean)
print("Positive numbers", positive_num)
print("Negative numbers", negative_num)