gift = int(input("Value of gift: "))

pay = 0
if gift < 5000:
    print("No tax!")
elif gift >= 5000 and gift < 25000:
    pay = 100 + ((gift - 5000) * 0.08)
    print("Amount of tax:", pay, "euros")
elif gift >= 25000 and gift < 55000:
    pay = 1700 + ((gift - 25000) * 0.10)
    print("Amount of tax:", pay, "euros")
elif gift >= 55000 and gift < 200000:
    pay = 4700 + ((gift - 55000) * 0.12)
    print("Amount of tax:", pay, "euros")
elif gift >= 200000 and gift < 1000000:
    pay = 22100 + ((gift - 200000) * 0.15)
    print("Amount of tax:", pay, "euros")
else:
    pay = 142100 + ((gift - 1000000) * 0.17)
    print("Amount of tax:", pay, "euros")

