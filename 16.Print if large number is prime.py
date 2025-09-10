n = int(input())
# n is a variable to store the numbers entered by the user
# input() function is used to take input from the user
# int() function is used to convert the input to an integer

prime = True
i = 2
while prime and i < n//2 + 1:
    if n % i == 0:
        prime = False
    i += 1
if prime:
    print("Prime")
else:
    print("Not prime")