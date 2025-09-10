n = int(input())
# n is a variable to store the numbers entered by the user
# input() function is used to take input from the user
# int() function is used to convert the input to an integer


# With the condition that the input is < 100 we can simply check if the number is prime
# by cheking if it is divisible by any number from 2, 3, 5, 7, 11
if n % 2 == 0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0 or n % 11 == 0:
    print("Not prime")
else:
    print("Prime")