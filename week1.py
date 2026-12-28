
# Student Marks Report System

# Student names and marks in 5 subjects (each out of 100)
students = {
    "Rahul":  [85, 78, 92, 88, 80],
    "Priya":  [95, 91, 89, 97, 93],
    "Arjun":  [45, 52, 38, 60, 41],
    "Sneha":  [72, 65, 70, 68, 75],
    "Kiran":  [55, 30, 62, 48, 50],
}

PASS_MARK = 35

print("=" * 40)
print("        STUDENT MARKS REPORT")
print("=" * 40)

passed = 0

for name, marks in students.items():
    total = sum(marks)
    average = total / len(marks)

    # A student must pass every subject
    if min(marks) >= PASS_MARK:
        result = "PASS"
        passed += 1
        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"
        else:
            grade = "E"
    else:
        result = "FAIL"
        grade = "F"

    print(f"Name    : {name}")
    print(f"Marks   : {marks}")
    print(f"Total   : {total} / {len(marks) * 100}")
    print(f"Average : {average:.2f}")
    print(f"Grade   : {grade}")
    print(f"Result  : {result}")
    print("-" * 40)

print(f"Total students : {len(students)}")
print(f"Passed         : {passed}")
print(f"Failed         : {len(students) - passed}")