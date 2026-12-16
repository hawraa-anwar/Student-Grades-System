# Student Grades Management System

print("===== Student Grades System =====")

student_name = input("Enter student name: ")

math_grade = float(input("Enter Math grade: "))
science_grade = float(input("Enter Science grade: "))
english_grade = float(input("Enter English grade: "))

average = (math_grade + science_grade + english_grade) / 3

print("\n===== Student Report =====")
print("Student Name:", student_name)
print("Math Grade:", math_grade)
print("Science Grade:", science_grade)
print("English Grade:", english_grade)
print("Average:", round(average, 2))

if average >= 50:
    print("Result: PASS")
else:
    print("Result: FAIL")

print("==========================")
