#3. Check whether a number is completely divisible by another number
a = int(input("Enter number: "))
b = int(input("Enter divisor: "))

if a % b == 0:
    print("Divisible")
else:
    print("Not Divisible")
