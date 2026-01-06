#21. Find the sum of odd digits in a number
n = int(input("Enter number: "))
sum = 0

while n > 0:
    d = n % 10
    if d % 2 != 0:
        sum += d
    n //= 10

print("Sum of odd digits =", sum)
