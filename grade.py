'''13. Write a Python program to read percentage of marks scored by a student in an examination
and print the percentage of marks along with the grade obtained using the following conditions
(a) percentage ≥ 90 “O(Outstanding)”
(b) percentage ≥ 85 and percentage < 90, “A+ (Excellent)”
(c) percentage ≥ 80 and percentage < 85, “A (Very Good)”
(d) percentage ≥ 70 and percentage < 80, “B+ (Good)”
(e) percentage ≥ 60 and percentage < 70, “B (Above Average)”
(f) percentage ≥ 50 and percentage < 60, “C (Average)”
(g) percentage ≥ 45 and percentage < 50, “P (Pass)”
(h) percentage < 45 “F (Fail)”'''
p = float(input("Enter percentage: "))

if p >= 90:
    grade = "O (Outstanding)"
elif p >= 85:
    grade = "A+ (Excellent)"
elif p >= 80:
    grade = "A (Very Good)"
elif p >= 70:
    grade = "B+ (Good)"
elif p >= 60:
    grade = "B (Above Average)"
elif p >= 50:
    grade = "C (Average)"
elif p >= 45:
    grade = "P (Pass)"
else:
    grade = "F (Fail)"

print("Grade:", grade)
