#7. A Python program to read a number N and print the even numbers in reverse order starting from N
n = int(input("Enter N: "))

for i in range(n, 0, -1):
    if i % 2 == 0:
        print(i)
