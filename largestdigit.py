#6. Find the large digit in a two-digit number
n = int(input("Enter two digit number: "))

d1 = n // 10
d2 = n % 10

print("Largest digit =", max(d1, d2))
