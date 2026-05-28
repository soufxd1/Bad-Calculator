import time

firstnumber = input("What is the first number or base for power? ")
secondnumber = input("What is the second number or exponent for power? ")

if not firstnumber.isdigit() or not secondnumber.isdigit():
    print("Please enter valid numbers ⚠️")
    time.sleep(3)
    exit()

select_operator = input("What operator do you want to use? (plus, minus, multiply, divide, power) ")

plus = int(firstnumber) + int(secondnumber)
minus = int(firstnumber) - int(secondnumber)
multiply = int(firstnumber) * int(secondnumber)
def power(a, b):
    return int(a) ** int(b)


if select_operator == "plus" or select_operator == "+":
    print(plus)
elif select_operator == "minus" or select_operator == "-":
    print(minus)
elif select_operator == "multiply" or select_operator == "*":
    print(multiply)
elif select_operator == "divide" or select_operator == "/":
    if int(secondnumber) == 0:
        print("You can't divide by 0 ⚠️")
        time.sleep(3)
        exit()
    divide = round(int(firstnumber) / int(secondnumber), 2)
    print(divide)
elif select_operator == "power" or select_operator == "**":
    print(power(firstnumber, secondnumber))
else:
    print("Invalid operator ⚠️")
    time.sleep(3)
    exit()

input("Press Enter to exit... ✅")