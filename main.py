# FULL SCHOOL RESULT SYSTEM - All 7 Classes
import json
import os

# --- All Classes and Their Subjects ---
all_classes = {
    "1": {"name": "Class 1", "subjects": ["Urdu", "English", "Math"], "file": "class1.json"},
    "2": {"name": "Class 2", "subjects": ["Urdu", "English", "Math",], "file": "class2.json"},
    "3": {"name": "Class 3", "subjects": ["Urdu", "English", "Math", "Science", "Islamiat", "Social Studies"], "file": "class3.json"},
    "4": {"name": "Class 4", "subjects": ["Urdu", "English", "Math", "Science", "Islamiat", "Social Studies"], "file": "class4.json"},
    "5": {"name": "Class 5", "subjects": ["Urdu", "English", "Math", "Science", "Islamiat", "Social Studies"], "file": "class5.json"},
    "6": {"name": "Class 6", "subjects": ["Urdu", "English", "Math", "Science", "Islamiat", "Computer", "Social Studies", "Media Mind"], "file": "class6.json"},
    "7": {"name": "Class 7", "subjects": ["Urdu", "English", "Math", "Science", "Islamiat", "Computer", "Social Studies", "Media Mind"], "file": "class7.json"},
}

def get_grade(p):
    if p >= 80: return "A+"
    elif p >= 70: return "A"
    elif p >= 60: return "B"
    elif p >= 50: return "C"
    elif p >= 40: return "D"
    else: return "Fail"

def load_students(filename):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f)
    return []

def save_students(filename, students):
    with open(filename, "w") as f:
        json.dump(students, f)
    print("Data Saved!")

# --- STEP 1: Choose Class ---
print("=== SELECT CLASS ===")
for key, info in all_classes.items():
    print(f"{key}. {info['name']}")

class_choice = input("Which class? Enter 1-7: ")
if class_choice not in all_classes:
    print("Wrong class!")
    exit()

class_info = all_classes[class_choice]
subjects = class_info["subjects"]
filename = class_info["file"]
students = load_students(filename)
total_marks = len(subjects) * 100

print(f"\nYou are in {class_info['name']} - Total Marks: {total_marks}")

def show_result(student):
    total = sum(student["marks"])
    perc = total / len(subjects)
    print(f"\nName: {student['name']} | Roll: {student['roll']}")
    print(f"Total: {total} / {total_marks} | Percentage: {perc:.1f}% | Grade: {get_grade(perc)}")
    for sub, mark in zip(subjects, student["marks"]):
        print(f"{sub}: {mark}")
    print("-" * 40)

# --- STEP 2: Same Menu as before ---
while True:
    print(f"\n=== {class_info['name']} MENU ===")
    print("1. Show All Results")
    print("2. Search by Name / Roll No")
    print("3. Add New Student")
    print("4. Show Topper")
    print("5. Back to Class Selection / Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        if not students: print("No students yet!")
        for s in students: show_result(s)

    elif choice == "2":
        search = input("Enter Name OR Roll No: ").strip()
        found = None
        if search.isdigit():
            for s in students:
                if s["roll"] == int(search): found = s
        else:
            for s in students:
                if s["name"].lower() == search.lower(): found = s
        if found: show_result(found)
        else: print("Student not found!")

    elif choice == "3":
        name = input("Enter Student Name: ")
        roll = int(input("Enter Roll No: "))
        marks = []
        print("Enter marks (out of 100):")
        for sub in subjects:
            marks.append(int(input(f"{sub}: ")))
        students.append({"name": name, "roll": roll, "marks": marks})
        save_students(filename, students)
        print(f"{name} added!")

    elif choice == "4":
        if students:
            topper = max(students, key=lambda s: sum(s["marks"]))
            print(f"\nTOPPER: {topper['name']} - Total {sum(topper['marks'])}")
            show_result(topper)
        else: print("No students yet!")

    elif choice == "5":
        save_students(filename, students)
        print("Allah Hafiz!")
        break
    else:
        print("Wrong choice!")
