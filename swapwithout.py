#9. Swap 2 numbers without using a temporary variable.
a = int(input("Enter a: "))
b = int(input("Enter b: "))

a, b = b, a

print("a =", a)
print("b =", b)
