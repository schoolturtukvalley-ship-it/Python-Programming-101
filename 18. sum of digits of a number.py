n = int(input())
total_sum = 0
while n > 0:   
    digit = n % 10
    total_sum += digit
    n = n // 10
print(total_sum)