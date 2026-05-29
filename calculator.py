import time

firstnumber = input("What is the first number? ")
secondnumber = input("What is the second number? ")

if not firstnumber.isdigit() or not secondnumber.isdigit():
    print("Please enter valid numbers ⚠️")
    time.sleep(3)
    exit()

select_operator = input("What operator do you want to use? (plus, minus, multiply, divide, power, square, even or odd) ")

plus = int(firstnumber) + int(secondnumber)
minus = int(firstnumber) - int(secondnumber)
multiply = int(firstnumber) * int(secondnumber)
def power(a, b):
    return int(a) ** int(b)
def even_or_odd(num):
    if num % 2 == 0:
        return "even"
    else:
        return "odd"
def square(num):
    return int(num) ** 2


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
elif select_operator == "square" or select_operator == "^":
    print(f"{firstnumber} squared is {square(firstnumber)} and {secondnumber} squared is {square(secondnumber)}")
elif select_operator == "even or odd" or select_operator == "evenodd":
    print(f"{firstnumber} is {even_or_odd(int(firstnumber))} and {secondnumber} is {even_or_odd(int(secondnumber))}")
else:
    print("Invalid operator ⚠️")
    time.sleep(3)
    exit()

input("Press Enter to exit... ✅")
