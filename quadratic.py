#9. Determine the nature of the solution of the quadratic equation
a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

d = b*b - 4*a*c

if d > 0:
    print("Real and Different")
elif d == 0:
    print("Real and Same")
else:
    print("Imaginary")
