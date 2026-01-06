#6. Area and perimeter of a triangle ( p=a+b+c, a=sqrt(s(s-a)s-b)(s-c))
a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

p = a + b + c
s = p / 2

area = (s * (s - a) * (s - b) * (s - c)) ** 0.5

print("Perimeter =", p)
print("Area =", area)
