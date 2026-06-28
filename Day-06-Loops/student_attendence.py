
studentsAttendance = []
for i in range(5):
    studentsName = input("Enter student name: ")
    studentsAttendance.append(studentsName)

print("\nAttendance List")
print("--------------")

for index, studentName in enumerate(studentsAttendance, start=1):
    print(f"{index}.{studentName}")
