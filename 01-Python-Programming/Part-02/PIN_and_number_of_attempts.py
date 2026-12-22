key_pin = 4321

attempts = 1
while True:
    type_pin = int(input("PIN: "))
    
    if key_pin == type_pin:
        break
    else:
        print("Wrong")
        attempts += 1

if attempts > 1:
    print("Correct! It took you", attempts, "attempts")
else:
    print("Correct! It only took you one single attempt!")