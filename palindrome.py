#20. Check whether a number is palindrome or not
n = int(input("Enter number: "))
temp = n
rev = 0

while n > 0:
    rev = rev*10 + n%10
    n //= 10

if rev == temp:
    print("Palindrome")
else:
    print("Not Palindrome")
