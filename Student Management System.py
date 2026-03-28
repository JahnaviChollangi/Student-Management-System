students = []

def add_student():
    name = input("Enter name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")

    student = {"name": name, "roll": roll, "marks": marks}
    students.append(student)

    print("Student added successfully!")

def view_students():
    if not students:
        print("No students found")
    else:
        for s in students:
            print(s)

def update_student():
    roll = input("Enter roll number to update: ")
    for s in students:
        if s["roll"] == roll:
            s["name"] = input("Enter new name: ")
            s["marks"] = input("Enter new marks: ")
            print("Updated successfully!")
            return
    print("Student not found")

def delete_student():
    roll = input("Enter roll number to delete: ")
    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Deleted successfully!")
            return
    print("Student not found")

while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice")
def view_students():
    if not students:
        print("No students found")
    else:
        print("\nStudent List:")
        for s in students:
            print("Name:", s["name"])
            print("Roll:", s["roll"])
            print("Marks:", s["marks"])
            print("-------------------")
def search_student():
    roll = input("Enter roll number to search: ")
    for s in students:
        if s["roll"] == roll:
            print("Student Found:")
            print(s)
            return
    print("Student not found")
def add_student():
    name = input("Enter name: ")
    roll = input("Enter roll number: ")
    marks = int(input("Enter marks: "))

    percentage = marks  # simple (out of 100)

    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "percentage": percentage
    }

    students.append(student)
    print("Student added successfully!")
import json

def save_data():
    with open("students.json", "w") as f:
        json.dump(students, f)

def load_data():
    global students
    try:
        with open("students.json", "r") as f:
            students = json.load(f)
    except:
        students = []
while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Exit 6.Search")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
        save_data()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()
        save_data()

    elif choice == "4":
        delete_student()
        save_data()

    elif choice == "5":
        print("Exiting...")
        break

    elif choice == "6":
        search_student()

    else:
        print("Invalid choice")
load_data()   # VERY IMPORTANT

while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Exit 6.Search")
    
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
        save_data()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()
        save_data()

    elif choice == "4":
        delete_student()
        save_data()

    elif choice == "5":
        print("Exiting program...")
        break   # VERY IMPORTANT

    elif choice == "6":
        search_student()

    else:
        print("Invalid choice")
def update_student():
    roll = input("Enter roll number to update: ")
    for s in students:
        if s["roll"] == roll:
            s["name"] = input("Enter new name: ")
            s["marks"] = int(input("Enter new marks: "))
            print("Student updated successfully!")
            return
    print("Student not found")
