print("==== STUDENT ATTENDANCE MANAGER====")

name = input("Enter student name:")

total_classes = int(input("Enter total classes:"))
present = int(input("Enter present day:"))
absent = total_classes - present

percentage = (present / total_classes) * 100

print("\n--- ATTENDANCE REPORT---")
print("Student Name:",name)
print("Total Classes:", total_classes)
print("Present:",present)
print("Absent:",absent)
print("Attendance Persentage:", round(percentage,2),"%")

if percentage >= 75:
    print("Status: Eligible")
else:
    print("Status: Short Attendance")