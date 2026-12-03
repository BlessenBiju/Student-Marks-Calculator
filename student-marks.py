math_marks = float(input("Enter marks for Mathematics: "))
python_marks = float(input("Enter marks for Python: "))
chemistry_marks = float(input("Enter marks for Chemistry: "))
total_marks = math_marks + python_marks + chemistry_marks
average_marks = total_marks / 3
if average_marks >= 80:
    grade = "Grade A"
elif average_marks >= 60:
    grade = "Grade B"
else:
    grade = "Grade C"
print("\n--- Student Result ---")
print("Total Marks =",total_marks)
print("Average Marks =",average_marks)
print("Grade =",grade)
