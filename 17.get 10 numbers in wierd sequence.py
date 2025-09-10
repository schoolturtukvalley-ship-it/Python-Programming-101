# Weird Sequence is such that
# if the number is even, divide it by 2
# if the number is odd, multiply it by 3 and add 1
n = int(input())
# n is a variable to store the numbers entered by the user
# input() function is used to take input from the user
# int() function is used to convert the input to an integer 

i = 0
while i < 10:   
    print(n)
    if n % 2 == 0:
        n = n // 2
    else:
        n = n * 3 + 1
    i += 1