students = []

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"

def add_student():
    print("\n===== ADD STUDENT =====")

    name = input("Enter Student Name: ")

    marks1 = float(input("Enter Subject 1 Marks: "))
    marks2 = float(input("Enter Subject 2 Marks: "))
    marks3 = float(input("Enter Subject 3 Marks: "))

    total = marks1 + marks2 + marks3
    percentage = total / 3

    grade = calculate_grade(percentage)

    student = {
        "name": name,
        "marks1": marks1,
        "marks2": marks2,
        "marks3": marks3,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)

    print("\nStudent Added Successfully!")

def display_students():

    if len(students) == 0:
        print("\nNo Student Records Found!")
        return

    print("\n===== STUDENT RECORDS =====")

    for s in students:
        print("\n-----------------------------")
        print("Name       :", s["name"])
        print("Subject 1  :", s["marks1"])
        print("Subject 2  :", s["marks2"])
        print("Subject 3  :", s["marks3"])
        print("Total      :", s["total"])
        print("Percentage :", round(s["percentage"], 2))
        print("Grade      :", s["grade"])

def search_student():

    if len(students) == 0:
        print("\nNo Student Records Found!")
        return

    name = input("\nEnter Student Name to Search: ")

    found = False

    for s in students:
        if s["name"].lower() == name.lower():

            print("\nStudent Found!")
            print("Name       :", s["name"])
            print("Percentage :", round(s["percentage"], 2))
            print("Grade      :", s["grade"])

            found = True

    if not found:
        print("\nStudent Not Found!")

def find_topper():

    if len(students) == 0:
        print("\nNo Student Records Found!")
        return

    topper = max(students, key=lambda x: x["percentage"])

    print("\n===== CLASS TOPPER =====")
    print("Name       :", topper["name"])
    print("Percentage :", round(topper["percentage"], 2))
    print("Grade      :", topper["grade"])

def class_average():

    if len(students) == 0:
        print("\nNo Student Records Found!")
        return

    total_percentage = sum(s["percentage"] for s in students)

    average = total_percentage / len(students)

    print("\nClass Average Percentage =", round(average, 2))

def statistics():

    if len(students) == 0:
        print("\nNo Student Records Found!")
        return

    passed = 0
    failed = 0

    for s in students:
        if s["percentage"] >= 40:
            passed += 1
        else:
            failed += 1

    print("\n===== CLASS STATISTICS =====")
    print("Total Students :", len(students))
    print("Passed         :", passed)
    print("Failed         :", failed)

while True:

    print("\n")
    print("====================================")
    print(" ADVANCED STUDENT PERFORMANCE SYSTEM ")
    print("====================================")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Find Topper")
    print("5. Class Average")
    print("6. Statistics")
    print("7. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        find_topper()

    elif choice == "5":
        class_average()

    elif choice == "6":
        statistics()

    elif choice == "7":
        print("\nThank You!")
        break

    else:
        print("\nInvalid Choice!")