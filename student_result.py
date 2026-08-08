
students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\n--- Student {i+1} ---")
    name = input("Enter student name: ")

    num_subjects = int(input("Enter number of subjects: "))
    marks = []

    for j in range(num_subjects):
        m = int(input(f"Enter marks for subject {j+1}: "))
        marks.append(m)

    total = sum(marks)
    average = total / num_subjects

    # Grade system
    if average >= 90:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 40:
        grade = "C"
    else:
        grade = "Fail"

    students.append({
        "name": name,
        "total": total,
        "average": average,
        "grade": grade
    })

print("\n===== All Student Results =====")
topper = students[0]

for s in students:
    print(f"\nName: {s['name']}")
    print(f"Total: {s['total']}")
    print(f"Average: {s['average']:.2f}")
    print(f"Grade: {s['grade']}")

    if s["average"] > topper["average"]:
        topper = s

print("\nTopper of the Class")
print(f"Name: {topper['name']}")
print(f"Average: {topper['average']:.2f}")