#5. Find the sum of odd numbers in a set of N numbers
n = int(input("Enter N: "))
sum = 0

for i in range(n):
    x = int(input())
    if x % 2 != 0:
        sum += x

print("Sum of odd numbers =", sum)
