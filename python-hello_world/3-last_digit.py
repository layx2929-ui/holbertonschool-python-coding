#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
number2=str(number)

if number<0:
    if int(number2[-1]) < 6 and int(number2[-1])!=0:
        print(f"Last digit of {number2} and is -{number2[-1]} and is less than 6 and not 0 ")

    elif int(number2[-1]) == 0:
        print(f"Last digit of {number2} and is {number2[-1]} and is 0")
else:
    if int(number2[-1]) < 6 and int(number2[-1])!=0:
        print(f"Last digit of{number2} and is {number2[-1]} and is less than 6 and not 0 ")

    elif int(number2[-1]) == 0:
        print(f"Last digit of{number2} and is {number2[-1]} and is 0")

    else:
        print(f"Last digit of{number2} and is {number2[-1]} and is greater than 5 ")
