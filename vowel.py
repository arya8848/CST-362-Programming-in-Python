#7. Write a Python program that takes a single character as input from the user and checks if it is
#a vowel or a consonant. If the input is not an alphabetic character, print ”Invalid input.”
ch = input("Enter a character: ")

if ch.isalpha():
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Invalid input")
