#22. Find the difference between the sum of odd digits and even digits in a number
n = int(input("Enter number: "))
odd_sum = 0
even_sum = 0

while n > 0:
    d = n % 10
    if d % 2 == 0:
        even_sum += d
    else:
        odd_sum += d
    n //= 10

print("Difference =", odd_sum - even_sum)
