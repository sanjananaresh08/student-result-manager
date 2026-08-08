
students = []

def calculate_grade(avg):
    if avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    else:
        return "Fail"

def add_student():
    name = input("Enter student name: ")
    subjects = int(input("Enter number of subjects: "))

    marks = []
    for i in range(subjects):
        m = float(input(f"Enter marks for subject {i+1}: "))
        marks.append(m)

    total = sum(marks)
    avg = total / subjects
    grade = calculate_grade(avg)
    result = "PASS" if avg >= 40 else "FAIL"

    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "average": avg,
        "grade": grade,
        "result": result
    }

    students.append(student)
    print("Student added successfully!")

def view_students():
    if not students:
        print("No student data available.")
        return

    print("\n--- STUDENT LIST ---")
    for s in students:
        print(f"\nName: {s['name']}")
        print(f"Marks: {s['marks']}")
        print(f"Total: {s['total']}")
        print(f"Average: {s['average']:.2f}")
        print(f"Grade: {s['grade']}")
        print(f"Result: {s['result']}")

def search_student():
    name = input("Enter name to search: ").lower()
    found = False

    for s in students:
        if s["name"].lower() == name:
            print("\nStudent Found:")
            print(s)
            found = True

    if not found:
        print("Student not found")

def show_topper():
    if not students:
        print("No data available.")
        return

    topper = max(students, key=lambda x: x["average"])
    print("\nCLASS TOPPER")
    print(f"Name: {topper['name']}")
    print(f"Average: {topper['average']:.2f}")

def save_to_file():
    with open("results.txt", "w") as f:
        for s in students:
            f.write(f"{s['name']} | Avg: {s['average']:.2f} | Grade: {s['grade']} | {s['result']}\n")

    print("Data saved to results.txt")

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Show Topper")
    print("5. Save to File")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        show_topper()

    elif choice == "5":
        save_to_file()

    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print("Invalid choice, try again!")