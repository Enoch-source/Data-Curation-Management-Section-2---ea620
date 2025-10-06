import pandas as pd

data = []
while True:
    name = input("Enter student's name (or 'done' to finish): ").strip()
    if name.lower() == "done":
        break
    course = input("Enter course: ").strip()
    while True:
        grade_in = input("Enter final grade: ").strip()
        try:
            grade = float(grade_in)
            break
        except ValueError:
            print("Please enter a numeric grade.")
    data.append([name, course, grade])

df = pd.DataFrame(data, columns=["Student", "Course", "Grade"])
print(f"\nDataFrame created:\n{df}")

if not df.empty:
    course_query = input("\nEnter a course to calculate the average grade: ").strip()
    mask = df["Course"].str.strip().str.casefold() == course_query.strip().casefold()
    subset = df.loc[mask, "Grade"]
    if subset.empty:
        print(f"No records found for course: {course_query}")
    else:
        avg = subset.mean()
        mn = subset.min()
        mx = subset.max()
        print(f"The average grade for {course_query} is: {avg:.2f}")
        print(f"The minimum grade for {course_query} is: {mn:.2f}")
        print(f"The maximum grade for {course_query} is: {mx:.2f}")
else:
    print("No data entered.")