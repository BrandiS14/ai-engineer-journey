student = {
    "Name" : input("Enter Student Name: "),
    "Age" : int(input("Enter Student Age: ")),
    "Course" : input("Enter Student Course: ")
}

print("\nStudent Profile")

for key, value in student.items():
    print(key, ":",value)