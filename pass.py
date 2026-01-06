#8. Write a Python program that checks the strength of a password entered by the user. The
#program should categorize the password as: ”Weak” if it is less than 6 characters. ”Medium”
#if it is between 6 and 10 characters. ”Strong” if it is more than 10 characters.
pwd = input("Enter password: ")

if len(pwd) < 6:
    print("Weak")
elif len(pwd) <= 10:
    print("Medium")
else:
    print("Strong")
