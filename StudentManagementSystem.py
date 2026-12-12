
students = []

def add_student():
    roll = int(input("Enter Roll Number: "))
    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    marks = float(input("Enter Marks: "))

    student = {
        "Roll": roll,
        "Name": name,
        "Age": age,
        "Marks": marks
    }

    students.append(student)
    print("Student Added Successfully!")

def display_students():
    if len(students) == 0:
        print("No Student Records Found")
    else:
        for s in students:
            print("Roll Number:", s["Roll"])
            print("Name:", s["Name"])
            print("Age:", s["Age"])
            print("Marks:", s["Marks"])

def search_student():
    roll = int(input("Enter Roll Number to Search: "))

    for s in students:
        if s["Roll"] == roll:
            print("Student Found!")
            print("Name:", s["Name"])
            print("Age:", s["Age"])
            print("Marks:", s["Marks"])
            return

    print("Student Not Found")

def delete_student():
    roll = int(input("Enter Roll Number to Delete: "))

    for s in students:
        if s["Roll"] == roll:
            students.remove(s)
            print("Student Deleted Successfully!")
            return

    print("Student Not Found")


while True:
    print("STUDENT MANAGEMENT SYSTEM ")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        display_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")
