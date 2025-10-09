student_grades = {"Priya": [90, 94, 95, 92],
                  "Amanda": [81, 72, 87, 89],
                  "Diego": [93, 99, 86, 91],
                  "Yuki": [92, 85, 88, 90]}

for student, grades in student_grades.items():
    avg_grade = sum(grades) / len(grades)
    if avg_grade >= 90:
        letter = "A"
    elif avg_grade >= 80:
        letter = "B"
    elif avg_grade >= 65:
        letter = "C"
    else:
        letter = "F"
    print(f"{student} receives a {letter}.")
