#6. Write a Python program to print even numbers from a starting number to an ending number
start = int(input("Start: "))
end = int(input("End: "))

for i in range(start, end+1):
    if i % 2 == 0:
        print(i)
